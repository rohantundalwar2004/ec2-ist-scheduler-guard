import os
from datetime import datetime, time
from zoneinfo import ZoneInfo
import boto3

REGION = os.environ.get("TARGET_REGION", "ap-south-1")
IST = ZoneInfo("Asia/Kolkata")
ec2 = boto3.client("ec2", region_name=REGION)

# 24-hour IST windows per candidate Name tag: list of (start_HHMM, end_HHMM)
CANDIDATE_SCHEDULES = {
    "Sandeep": [("04:00", "06:00"), ("19:00", "21:00")],
    "Snehal": [("21:00", "02:00")],
    "Paras": [("11:00", "16:00")],
    "Om": [("14:00", "16:00"), ("01:00", "03:00")],
}


def _parse_hhmm(hhmm: str) -> time:
    hour, minute = map(int, hhmm.split(":"))
    return time(hour=hour, minute=minute)


def _in_window(now_t: time, start_s: str, end_s: str) -> bool:
    start_t = _parse_hhmm(start_s)
    end_t = _parse_hhmm(end_s)
    if start_t <= end_t:
        return start_t <= now_t < end_t
    # Handles shifts crossing midnight (e.g., 21:00 to 02:00)
    return now_t >= start_t or now_t < end_t


def is_candidate_active(candidate: str, now_ist: datetime) -> bool:
    windows = CANDIDATE_SCHEDULES.get(candidate, [])
    return any(_in_window(now_ist.time(), start_s, end_s) for start_s, end_s in windows)


def _get_managed_instances() -> list[dict]:
    filters = [{
        "Name": "tag:Name",
        "Values": list(CANDIDATE_SCHEDULES.keys()),
    }]
    instances = []
    paginator = ec2.get_paginator("describe_instances")
    for page in paginator.paginate(Filters=filters):
        for reservation in page.get("Reservations", []):
            for inst in reservation.get("Instances", []):
                state = inst["State"]["Name"]
                if state in ("running", "stopped", "pending", "stopping"):
                    name_tag = next(
                        (t["Value"] for t in inst.get("Tags", []) if t["Key"] == "Name"),
                        None,
                    )
                    if name_tag in CANDIDATE_SCHEDULES:
                        instances.append({
                            "InstanceId": inst["InstanceId"],
                            "Name": name_tag,
                            "State": state,
                        })
    return instances


def lambda_handler(event, context):
    now_ist = datetime.now(IST)
    managed_instances = _get_managed_instances()

    to_start = []
    to_stop = []
    evaluations = []

    for inst in managed_instances:
        name = inst["Name"]
        inst_id = inst["InstanceId"]
        state = inst["State"]
        should_run = is_candidate_active(name, now_ist)

        evaluations.append({
            "name": name,
            "id": inst_id,
            "state": state,
            "scheduled_active": should_run,
        })

        if should_run and state == "stopped":
            to_start.append(inst_id)
        elif not should_run and state == "running":
            to_stop.append(inst_id)

    if to_start:
        ec2.start_instances(InstanceIds=to_start)
    if to_stop:
        ec2.stop_instances(InstanceIds=to_stop)

    return {
        "mode": "schedule-only",
        "evaluated_ist": now_ist.strftime("%Y-%m-%d %H:%M:%S %Z"),
        "changes": {
            "started": to_start,
            "stopped": to_stop,
        },
        "evaluations": evaluations,
    }
