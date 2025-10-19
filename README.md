# 📦 AWS Lambda: S3 Event Logger to DynamoDB

This project defines an AWS Lambda function that automatically logs metadata from newly uploaded S3 objects into a DynamoDB table named `harsh_table`. It uses Python and the `boto3` SDK to interact with AWS services.

---

## 🚀 Features

- Triggered by S3 `ObjectCreated` events
- Extracts bucket name, object key, size, event time, and event name
- Stores metadata in DynamoDB with a unique UUID
- Designed for serverless automation and audit logging

---

## 🧠 How It Works

1. **S3 Upload** → triggers Lambda
2. **Lambda** extracts metadata from the event
3. **DynamoDB** stores the metadata as a new item

---

## 📸 ScreenShots

