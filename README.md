# 🧹 AWS Lambda Cleanup Starter (EC2 & EBS)

This project is a **beginner-friendly AWS Lambda function** that helps you clean up unused resources in your AWS account.

It is designed as a **starting point** — simple, safe, and easy to extend.

---

## 🚀 What This Lambda Does

* Deletes **unattached EBS volumes** older than 30 days
* Deletes **snapshots of deleted volumes** older than 30 days

This helps reduce unnecessary cloud costs.

---

## 🧠 Why This Matters

In AWS:

* Volumes continue costing money even if unused
* Snapshots remain forever unless manually deleted

This Lambda automates basic cleanup.

---

## ⚙️ Prerequisites

* AWS account
* Basic understanding of AWS Lambda
* Permissions to create IAM roles

---

## 🛠️ Step 1 — Create IAM Role

Go to IAM → Roles → Create Role

### Trusted entity:

* AWS service → Lambda

### Attach permissions policy:

You can use a custom policy like this:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ec2:DescribeVolumes",
        "ec2:DeleteVolume",
        "ec2:DescribeSnapshots",
        "ec2:DeleteSnapshot"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## 🧪 Step 2 — Create Lambda Function

1. Go to AWS Lambda
2. Click **Create function**
3. Choose:

   * Runtime: Python 3.x
4. Attach the IAM role you created
5. Paste the provided Python code

---

## ⏱️ Step 3 — Add CloudWatch Trigger (Schedule)

1. Go to Lambda → Your Function
2. Click **Add Trigger**
3. Choose **EventBridge (CloudWatch Events)**
4. Create a rule:

   * Type: Schedule
   * Example: `rate(1 day)`

This will run the cleanup daily.

---

## 📊 Step 4 — Monitor Logs

Go to:

* CloudWatch → Logs → Log groups
* Find your Lambda logs

You will see:

```
Deleting volume: vol-xxxx
Deleting snapshot: snap-xxxx
```

---

## ⚠️ Safety Notes

* Only deletes resources older than **30 days**
* Does NOT touch attached volumes
* Always test in a non-production account first

---

## 🔧 Customization Ideas

* Change retention period (e.g., 7 days)
* Add tag-based protection (skip resources with tag `Keep=true`)
* Add email alerts (SNS)
* Extend to multi-region cleanup

---

## 🧑‍💻 Goal of This Repo

This is not a complete solution — it is a **learning entry point**.

You are expected to:

* Modify it
* Break it
* Improve it

---

## 📄 License

MIT — use it freely.
