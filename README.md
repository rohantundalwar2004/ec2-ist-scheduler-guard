# 🚀 EC2 IST Scheduler Guard

> An AWS Lambda-based automation solution that enforces secure EC2 instance scheduling based on Indian Standard Time (IST), while preventing unauthorized manual lifecycle operations using IAM guardrails.

![AWS](https://img.shields.io/badge/AWS-Lambda-orange?logo=amazonaws)
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Boto3](https://img.shields.io/badge/Boto3-AWS-green)
![IAM](https://img.shields.io/badge/IAM-Guardrails-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

Managing EC2 instances manually often leads to:

- Increased operational costs
- Human errors
- Instances running outside business hours
- Lack of governance over start/stop operations

This project automates EC2 scheduling using **AWS Lambda**, **Amazon EventBridge**, and **Python (Boto3)** while enforcing **IAM guardrails** to ensure only the scheduler can manage instance lifecycle operations.

---

# 🎯 Problem Statement

Organizations often require EC2 instances to run only during business hours. Manual management is:

- Error-prone
- Time-consuming
- Difficult to enforce consistently

Additionally, administrators may accidentally bypass scheduling by manually starting or stopping instances.

This solution provides:

- Automated scheduling
- IAM policy enforcement
- Centralized lifecycle control
- Reduced AWS costs
- Improved governance

---

# 🏗️ Architecture

```
        Amazon EventBridge
                │
                ▼
        AWS Lambda Function
                │
         Python + Boto3
                │
                ▼
        Amazon EC2 Instances
                │
        IAM Guardrail Policy
                │
                ▼
 Prevent Unauthorized Manual Actions
```

---

# ✨ Features

- ✅ Automatic EC2 Start/Stop
- ✅ IST Timezone Support
- ✅ Python Boto3 Automation
- ✅ EventBridge Scheduling
- ✅ IAM Guardrail Policy
- ✅ Cost Optimization
- ✅ Secure Lifecycle Management
- ✅ Easy to Extend

---

# 🛠️ AWS Services Used

| Service | Purpose |
|----------|---------|
| AWS Lambda | Executes scheduler |
| Amazon EC2 | Target instances |
| Amazon EventBridge | Scheduled trigger |
| AWS IAM | Security & permissions |
| Amazon CloudWatch | Logging & monitoring |

---

# ⚙️ Workflow

1. EventBridge triggers Lambda on schedule.
2. Lambda checks current IST time.
3. Lambda identifies EC2 instances.
4. Depending on the schedule:
   - Start instances
   - Stop instances
5. IAM policy prevents unauthorized manual lifecycle actions.
6. CloudWatch stores execution logs.

---

# 🔐 Security

This project follows the **Principle of Least Privilege**.

Implemented security measures include:

- Dedicated Lambda execution role
- IAM Guardrail Policy
- Restricted EC2 lifecycle permissions
- CloudWatch logging
- No hardcoded credentials

---

# 📷 Project Evidence

## 1️⃣ Lambda Function

Python implementation of the scheduler using **Boto3** and **ZoneInfo**.

<p align="center">
<img src="docs/screenshots/01-lambda-function-code.png" width="900">
</p>

---

## 2️⃣ Lambda Execution Role

IAM execution role assigned to the Lambda function.

<p align="center">
<img src="docs/screenshots/02-lambda-execution-role.png" width="900">
</p>

---

## 3️⃣ IAM Guardrail Policy

Custom IAM policy enforcing secure EC2 lifecycle management.

<p align="center">
<img src="docs/screenshots/03-iam-deny-policy-json.png" width="900">
</p>

---

## 4️⃣ IAM Role Permissions

Execution role with required AWS managed policies and custom guardrail.

<p align="center">
<img src="docs/screenshots/04-policy-simulator-role-allowed.png" width="900">
</p>

---

## 5️⃣ Schedule Execution Result

Successful EC2 lifecycle automation.

<p align="center">
<img src="docs/screenshots/05-schedule-sync-result.png" width="900">
</p>

---

# 📁 Repository Structure

```
ec2-ist-scheduler-guard/
│
├── README.md
├── LICENSE
├── .gitignore
└── docs/
    └── screenshots/
        ├── 01-lambda-function-code.png
        ├── 02-lambda-execution-role.png
        ├── 03-iam-deny-policy-json.png
        ├── 04-policy-simulator-role-allowed.png
        └── 05-schedule-sync-result.png
```

---

# 🚀 Future Improvements

- AWS Systems Manager integration
- SNS notifications
- Multi-region scheduling
- Holiday calendar support
- DynamoDB-based schedules
- Terraform deployment
- CloudFormation template

---

# 📚 Skills Demonstrated

- AWS Lambda
- Amazon EC2
- IAM
- Amazon EventBridge
- CloudWatch
- Python
- Boto3
- Serverless Computing
- Cloud Security
- AWS Automation

---

# 👨‍💻 Author

**Rohan Tundalwar**

GitHub: https://github.com/rohantundalwar2004

---

## ⭐ If you found this project useful, consider giving it a star!
