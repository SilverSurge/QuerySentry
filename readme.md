# Query Sentry: Natural Language to SQL

## Project Overview

**Query Sentry** is a serverless system that converts **natural language queries** into **safe SQL queries** for a PostgreSQL database. This project demonstrates real-world cloud engineering skills including Terraform-based IaC, VPC networking, IAM management, and AI model integration.

It leverages **AWS Lambda, RDS, and Bedrock** to provide:

1. Database schema introspection
2. SQL query generation using AI
3. Rule base query safety classification
4. VPC secured, fully serverless deployment

## Architecture Diagram

```
+----------------+      +----------------+      +-------------------+
|   Client/API   | ---> |   AWS Lambda   | ---> |  Amazon Bedrock   |
+----------------+      +----------------+      +-------------------+
                                  |
                                  v
                             +----------+
                             |   RDS    |
                             +----------+
```

## Tech Stack

| Layer                  | Technology                                     |
| ---------------------- | ---------------------------------------------- |
| Infrastructure as Code | Terraform                                      |
| Compute                | AWS Lambda (Python 3.11)                       |
| Database               | PostgreSQL (RDS, private VPC)                  |
| AI Model               | Amazon Bedrock (Titan Text Express)            |
| Networking             | VPC, Subnets, Security Groups, DB Subnet Group |
| CI/CD / Deployment     | Terraform, Docker (for Lambda layers)          |
| Logging & Monitoring   | CloudWatch Logs                                |

## Usage

0. Clone the repository.
1. Install the dependencies in `./layer/python` directory.
2. Create `terraform.tfvars` and set the following variables: `db_name`, `db_username`, `db_password`, `model_id`.
3. Terraform init, apply, and deploy.
4. Invoke lambda function.

## Next Steps

1. Persist the queries and outputs in `DynamoDB`.
