# CDK Python Implementation

Deploys the Visual Serverless Application using AWS CDK with Python.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate    # Linux/Mac
# .venv\Scripts\activate.bat  # Windows

pip install -r requirements.txt
```

## Deploy

```bash
# Bootstrap CDK (first time only per account/region)
cdk bootstrap

# Synthesize CloudFormation template
cdk synth

# Deploy
cdk deploy VisualServerlessAppStack

# View outputs
cdk ls --long
```

## Test

```bash
pip install pytest
pytest tests/ -v
```

## Destroy

```bash
cdk destroy VisualServerlessAppStack
```

## Project Structure

```
cdk-python/
├── app.py            # CDK app entry point
├── cdk.json          # CDK configuration
├── setup.py          # Python package setup
├── requirements.txt  # Runtime dependencies
└── README.md
```
