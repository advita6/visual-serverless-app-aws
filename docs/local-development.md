# Local Development Guide

## Running Lambda Locally with AWS SAM

### Prerequisites
```bash
# Install SAM CLI
pip install aws-sam-cli
# or
brew install aws-sam-cli   # macOS
```

### SAM Template (template.yaml)
The `cloudformation/cloudformation.yaml` is SAM-compatible. Use it directly:

```bash
sam local start-api \
  --template cloudformation/cloudformation.yaml \
  --env-vars env.json \
  --port 3000
```

### Environment Variables (env.json)
```json
{
  "UsersFunction": {
    "DYNAMODB_TABLE": "local-users-table"
  }
}
```

## Running DynamoDB Locally

### Using Docker
```bash
docker run -p 8000:8000 amazon/dynamodb-local
```

### Create Local Table
```bash
aws dynamodb create-table \
  --table-name local-users-table \
  --attribute-definitions AttributeName=userId,AttributeType=S \
  --key-schema AttributeName=userId,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --endpoint-url http://localhost:8000
```

## Unit Testing Lambda

```bash
cd lambda
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest test_handler.py -v --tb=short
```

## Testing CDK TypeScript

```bash
cd cdk-typescript
npm install
npm test
```

## Linting

```bash
# Python
pip install flake8 black
flake8 lambda/ --max-line-length=120
black lambda/

# TypeScript
cd cdk-typescript
npx eslint lib/ --ext .ts
```
