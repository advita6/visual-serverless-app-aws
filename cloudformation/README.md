# CloudFormation Implementation

Native AWS CloudFormation template for deploying the Visual Serverless Application.

## Files

| File                     | Description                                     |
|--------------------------|-------------------------------------------------|
| `cloudformation.yaml`    | Main stack template (API GW, Lambda, DynamoDB)  |
| `sam-local.yaml`         | SAM template for local testing                  |
| `cloudwatch-alarms.yaml` | Optional CloudWatch alarms add-on               |

## Deploy

```bash
# Create stack
aws cloudformation create-stack \
  --stack-name visual-serverless-app-dev \
  --template-body file://cloudformation.yaml \
  --parameters ParameterKey=Stage,ParameterValue=dev \
  --capabilities CAPABILITY_IAM

# Wait for completion
aws cloudformation wait stack-create-complete \
  --stack-name visual-serverless-app-dev

# Get API URL
aws cloudformation describe-stacks \
  --stack-name visual-serverless-app-dev \
  --query 'Stacks[0].Outputs[?OutputKey==`ApiEndpoint`].OutputValue' \
  --output text
```

## Update

```bash
aws cloudformation update-stack \
  --stack-name visual-serverless-app-dev \
  --template-body file://cloudformation.yaml \
  --parameters ParameterKey=Stage,ParameterValue=dev \
  --capabilities CAPABILITY_IAM
```

## Local Testing with SAM

```bash
sam local start-api --template sam-local.yaml --port 3000
# Then test: curl http://localhost:3000/local/users
```

## Parameters

| Parameter      | Default | Description               |
|----------------|---------|---------------------------|
| `Stage`        | `dev`   | Deployment stage          |
| `LambdaMemory` | `256`   | Lambda memory in MB       |
| `LambdaTimeout`| `30`    | Lambda timeout in seconds |
