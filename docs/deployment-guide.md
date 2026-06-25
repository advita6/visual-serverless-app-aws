# Deployment Guide

## Prerequisites

Before deploying, ensure you have:

1. **AWS Account** with permissions for: IAM, Lambda, API Gateway, DynamoDB, CloudFormation, SQS, CloudWatch, X-Ray
2. **AWS CLI v2** installed and configured (`aws configure`)
3. **IaC tool** of choice installed (see below)

## Option 1: CloudFormation

### Deploy
```bash
aws cloudformation create-stack \
  --stack-name visual-serverless-app-stack \
  --template-body file://cloudformation/cloudformation.yaml \
  --parameters ParameterKey=Stage,ParameterValue=dev \
  --capabilities CAPABILITY_IAM \
  --region us-east-1
```

### Monitor
```bash
aws cloudformation wait stack-create-complete \
  --stack-name visual-serverless-app-stack
```

### Get API URL
```bash
aws cloudformation describe-stacks \
  --stack-name visual-serverless-app-stack \
  --query 'Stacks[0].Outputs[?OutputKey==`ApiEndpoint`].OutputValue' \
  --output text
```

## Option 2: CDK TypeScript

```bash
cd cdk-typescript
npm install
cdk bootstrap   # Only needed once per account/region
cdk deploy VisualServerlessAppStack
```

## Option 3: CDK Python

```bash
cd cdk-python
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cdk bootstrap
cdk deploy VisualServerlessAppStack
```

## Option 4: Terraform

```bash
cd terraform
terraform init
terraform plan -var="stage=dev"
terraform apply -var="stage=dev" -auto-approve
```

## Option 5: Bash Scripts

```bash
chmod +x scripts/deploy.sh
./scripts/deploy.sh --tool cloudformation --stage dev
```

## Teardown

```bash
chmod +x scripts/destroy.sh
./scripts/destroy.sh --tool cloudformation --stage dev
```

## Environment Variables

| Variable        | Description                   | Default     |
|-----------------|-------------------------------|-------------|
| `Stage`         | Deployment stage              | `dev`       |
| `AWS_REGION`    | Target AWS region             | `us-east-1` |
| `STACK_NAME`    | CloudFormation stack name     | auto        |
