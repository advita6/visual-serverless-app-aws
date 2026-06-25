# Visual Serverless Application with AWS Infrastructure Composer

[![CI](https://github.com/advita6/visual-serverless-app-aws/actions/workflows/ci.yml/badge.svg)](https://github.com/advita6/visual-serverless-app-aws/actions/workflows/ci.yml)
[![Security](https://github.com/advita6/visual-serverless-app-aws/actions/workflows/security.yml/badge.svg)](https://github.com/advita6/visual-serverless-app-aws/actions/workflows/security.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-ready serverless REST API for user management, designed with **AWS Application Composer** and deployable via CloudFormation, CDK, or Terraform.

## Architecture

```
Client → API Gateway → Lambda (Python 3.11) → DynamoDB
                                  ↓
                            SQS Dead Letter Queue
                                  ↓
                          CloudWatch Logs + X-Ray
```

## AWS Services Used

| Service          | Purpose                                         |
|------------------|-------------------------------------------------|
| API Gateway      | REST API with CORS, request validation, X-Ray   |
| Lambda           | Business logic — CRUD operations on Users       |
| DynamoDB         | Primary data store (encrypted, PITR enabled)    |
| SQS              | Dead letter queue for failed Lambda invocations |
| CloudWatch Logs  | Lambda log storage with retention               |
| X-Ray            | End-to-end distributed tracing                  |
| IAM              | Least-privilege roles for Lambda and API GW     |

## IaC Implementations

| Tool              | Directory          | Language   |
|-------------------|--------------------|------------|
| CloudFormation    | `cloudformation/`  | YAML       |
| CDK TypeScript    | `cdk-typescript/`  | TypeScript |
| CDK Python        | `cdk-python/`      | Python     |
| Terraform         | `terraform/`       | HCL        |

## Project Structure

```
.
├── cloudformation/         # AWS CloudFormation templates
│   ├── cloudformation.yaml # Main stack
│   ├── sam-local.yaml      # SAM local testing
│   └── cloudwatch-alarms.yaml
├── cdk-typescript/         # CDK TypeScript implementation
├── cdk-python/             # CDK Python implementation
├── terraform/              # Terraform implementation
│   └── environments/       # Per-environment tfvars
├── lambda/                 # Lambda function source
│   ├── handler.py
│   ├── db.py
│   ├── errors.py
│   └── test_handler.py
├── scripts/                # Deploy & destroy shell scripts
├── postman/                # Postman API collection
├── docs/                   # Extended documentation
└── .github/                # CI/CD workflows, templates
```

## Quick Start

```bash
# Clone the repo
git clone https://github.com/advita6/visual-serverless-app-aws.git
cd visual-serverless-app-aws

# Deploy with CloudFormation (fastest)
make deploy-cfn STAGE=dev

# Or use the script
chmod +x scripts/deploy.sh
./scripts/deploy.sh --tool cloudformation --stage dev
```

## Documentation

- [Architecture Overview](docs/architecture.md)
- [API Reference](docs/api-reference.md)
- [Deployment Guide](docs/deployment-guide.md)
- [Local Development](docs/local-development.md)
- [IAM Policies](docs/iam-policies.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT
