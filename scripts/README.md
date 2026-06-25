# Deployment Scripts

Bash scripts for deploying and destroying the serverless stack across all supported IaC tools.

## deploy.sh

Unified deployment script supporting CloudFormation, CDK TypeScript, CDK Python, and Terraform.

### Usage

```bash
chmod +x deploy.sh
./deploy.sh --tool <tool> --stage <stage> [options]
```

### Options

| Flag         | Values                                        | Default          | Description            |
|--------------|-----------------------------------------------|------------------|------------------------|
| `--tool`     | `cloudformation`, `cdk-typescript`, `cdk-python`, `terraform` | `cloudformation` | IaC tool |
| `--stage`    | `dev`, `staging`, `prod`                      | `dev`            | Deployment stage       |
| `--region`   | Any AWS region                                | `us-east-1`      | Target region          |
| `--stack`    | Any string                                    | auto             | Stack name override    |

### Examples

```bash
# Deploy with CloudFormation to dev
./deploy.sh --tool cloudformation --stage dev

# Deploy with CDK TypeScript to staging
./deploy.sh --tool cdk-typescript --stage staging --region eu-west-1

# Deploy with Terraform to prod
./deploy.sh --tool terraform --stage prod
```

## destroy.sh

Tears down all resources deployed by deploy.sh.

```bash
./destroy.sh --tool cloudformation --stage dev
./destroy.sh --tool terraform --stage prod
```

> **Warning**: Destruction is irreversible. DynamoDB data will be lost unless you have backups.
