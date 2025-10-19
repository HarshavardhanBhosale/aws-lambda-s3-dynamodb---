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
<img width="794" height="239" alt="Creating a scalable " src="https://github.com/user-attachments/assets/b93214ea-0d61-49c1-bbcc-ed26c8fcf944" />

<img width="1098" height="601" alt="Screenshot 2025-10-19 131424" src="https://github.com/user-attachments/assets/f516fce0-3bb1-4239-9241-1f0124044b76" />
<img width="1504" height="527" alt="Screenshot 2025-10-19 131610" src="https://github.com/user-attachments/assets/f326378f-88e3-4e21-a2ed-2d004bbe25e1" />

not bucket Screenshot because of privacy

📄 License
MIT License – feel free to use, modify, and share.

✍️ Author
Harshavardhan
DevOps enthusiast | AWS learner | Creative technologist

