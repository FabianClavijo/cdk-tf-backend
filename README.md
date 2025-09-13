# Terraform Backend on AWS with CDK (Python)

This project provisions a **secure and production-ready Terraform remote backend** on AWS using **AWS CDK (Python)**.
It creates:

* An **S3 bucket** (versioned, encrypted, SSL-only, no public access) for Terraform state files.
* A **DynamoDB table** for Terraform state locking and consistency.

The stack is defined in Python code with AWS CDK, ensuring reproducibility and automation.

---

## 📐 Architecture

![Architecture](./docs/terraform-backend-aws.png)

* **S3 Bucket** → Stores Terraform state (`terraform.tfstate`).
* **DynamoDB Table** → Stores lock information to avoid concurrent state changes.
* **CDK Stack** → Manages lifecycle of both resources.

---

## 📂 Project Structure

```
cdk-tf-backend/
│
├── app.py                     # Entry point for CDK app
├── stacks/
│   └── tf_backend_stack.py    # CDK stack defining S3 + DynamoDB
├── requirements.txt           # Python dependencies (aws-cdk-lib, constructs)
├── cdk.json                   # Context & settings (optional)
└── README.md                  # Project documentation
```

---

## 🚀 Deployment

### 1. Install dependencies

* [AWS CLI v2](https://docs.aws.amazon.com/cli/) configured with a user that has `AdministratorAccess`.
* [Node.js (LTS)](https://nodejs.org/en) and [AWS CDK](https://docs.aws.amazon.com/cdk/).
* Python 3.9+ with `pip`.

```powershell
npm install -g aws-cdk
cdk --version
```

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Bootstrap CDK (only once per account/region)

```powershell
cdk bootstrap aws://<ACCOUNT_ID>/<REGION>
```

### 3. Deploy the stack

```powershell
cdk deploy
```

Outputs:

```
Outputs:
TfBackendStack.BucketName = tfstate-demo-yourunique123
TfBackendStack.TableName  = tfstate-locks
```

---

## ⚙️ Usage with Terraform

In your Terraform project, configure the backend:

```hcl
terraform {
  backend "s3" {
    bucket         = "tfstate-demo-yourunique123"  # from CDK output
    key            = "eks-demo/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "tfstate-locks"
    encrypt        = true
  }
}
```

Reinitialize:

```powershell
terraform init -reconfigure
```

Terraform will now store its state remotely in S3 with DynamoDB locks.

---

## 🛠️ Stack Contents

* **S3 bucket**

  * Versioning enabled
  * AES-256 server-side encryption
  * Blocked public access
  * Enforce SSL
* **DynamoDB table**

  * On-demand capacity mode
  * Primary key: `LockID` (string)

Both resources default to `RemovalPolicy.DESTROY` for demo purposes.
In production, update to `RETAIN` to avoid state loss.

---

## 🧹 Cleanup

Remove all resources with:

```powershell
cdk destroy
```

*(The stack enables `auto_delete_objects` so the S3 bucket will be emptied automatically.)*

---

## 📌 Notes

* **Account/Region:** The stack uses your current AWS CLI credentials. You may hardcode values in `app.py` with `cdk.Environment(account="123456789012", region="us-east-1")`.
* **Bucket name:** Must be globally unique in AWS. Override via `cdk.json` context or `-c bucketName=...`.
* **Permissions:** Ensure your CLI user has rights to manage S3, DynamoDB, and CloudFormation.

---

## 🔮 Next Steps

* Integrate this stack into a **multi-account CDK pipeline** for enterprise use.
* Add **KMS-managed encryption** for stricter compliance.
* Use **CDK Pipelines** to automate deployment of backend + Terraform stacks.
* Combine with **GitHub Actions** or **Azure DevOps pipelines** for CI/CD.

## 🔮 Deployment visualization

### 1) Console Output from CDK

![consoleOut](assets/succesfully-deployed.png)
\- Console print of deployed resources.

### 2) GUI resources visualization

![s3Bucket](assets/s3-bucket-GUI.png)
\- GUI of the S3 bucket.

![dynamoTable](assets/dynamodb-table-GUI.png)
\- GUI of the DynamoDB table.