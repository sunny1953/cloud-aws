Self-Hosted Nextcloud on AWS with Automated Start/Stop (Serverless Powered)

This project deploys a fully self-hosted Nextcloud server on AWS EC2, with automatic server startup, optional auto-shutdown when idle, and seamless access from mobile and web.
It uses AWS Lambda, S3, CloudWatch Events, and EC2 to reduce cloud costs and keep the system available only when needed.

🚀 Features

One-click server start using a public Lambda Function URL
→ Starts your EC2 instance automatically
→ Redirects you to the Nextcloud UI after the instance is running

Auto-stop EC2 instance during inactivity
→ Saves cost by shutting down after X minutes of idle time

S3 Object Storage for Nextcloud files
→ Durable, scalable storage backend

Mobile App Ready
→ Works with the official Nextcloud Android/iOS apps
→ Use your Lambda Function URL to auto-start your cloud from anywhere

Completely Self-Hosted & Private
→ You own your data
→ Secured inside AWS

🗂 Repository Structure
cloud-aws/
│
├── Ec2/
│   └── setup_nextcloud.sh         # Script used to configure Nextcloud on EC2
│
├── lambda/
│   ├── startnextcloud.py          # Lambda function to auto-start EC2 and redirect
│   └── stopnextcloud.py           # Lambda function to auto-stop EC2 when idle
│
├── nextcloud/
│   └── config.example.php         # Reference Nextcloud config file template
│
└── README.md                      # Project documentation

⚙️ Lambda Functions
startnextcloud.py

Starts the EC2 instance and returns a clickable Redirect button.

stopnextcloud.py

Stops the instance automatically based on CloudWatch scheduling.

🏗️ Architecture Overview

EC2 instance: Hosts the Nextcloud server

Elastic IP: Keeps the server accessible every time it starts

S3 Bucket: Stores user files (Nextcloud primary storage)

Lambda Start Function: Triggered manually via URL or mobile app

Lambda Stop Function: Stops EC2 on schedule or idle logic

CloudWatch Events: Optional automatic shutdown

📱 Mobile App Integration

The official Nextcloud app can use your Function URL as the server address.
When you enter the URL:

Lambda starts your EC2

Redirects to the Nextcloud login

Mobile app connects normally

🔧 Setup Steps

Deploy an EC2 instance (Ubuntu)

Configure Nextcloud using setup_nextcloud.sh

Create Lambda functions

Attach IAM roles

Connect S3 bucket to Nextcloud

Use Elastic IP for consistent public access

Enable auto-start & auto-stop

📦 Technologies Used

AWS EC2 – Compute for hosting Nextcloud

AWS S3 – Persistent object storage backend

AWS Lambda – Serverless automation

AWS CloudWatch – Rate based scheduling for auto-stop

Nextcloud – Open-source personal cloud solution

📘 How It Works (Simple Flow)

User opens the Function URL

Lambda starts EC2

Lambda waits for EC2 → responds with a redirect button


EC2 runs Nextcloud and serves UI

After 10 minutes idle → Lambda auto-stops EC2

🛡️ Security Notes

Keep your Function URL private

Use IAM Least Privilege for Lambda

Restrict S3 buckets

Optionally add SSL/HTTPS in future upgrades

👨‍💻 Author

Bharadwaj
B.Tech AIML

⭐ If this project helped you

Consider giving the repository a star 🌟 on GitHub!