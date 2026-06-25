# Terraform Implementation

This directory contains the Terraform configuration to deploy the visual serverless application on AWS.

## Files

| File           | Description                                      |
|----------------|--------------------------------------------------|
| `versions.tf`  | Provider version constraints                     |
| `variables.tf` | Input variables with defaults                    |
| `main.tf`      | All AWS resource definitions                     |
| `outputs.tf`   | Stack outputs (API URL, ARNs, etc.)              |

## Usage

### Initialize

```bash
terraform init
```

### Plan

```bash
terraform plan -var="stage=dev" -out=tfplan
```

### Apply

```bash
terraform apply tfplan
```

### Outputs

After apply, get the API endpoint:
```bash
terraform output api_endpoint
```

### Destroy

```bash
terraform destroy -var="stage=dev"
```

## Variables

| Variable         | Type   | Default    | Description              |
|------------------|--------|------------|--------------------------|
| `stage`          | string | `dev`      | Deployment stage         |
| `aws_region`     | string | `us-east-1`| Target region            |
| `lambda_timeout` | number | `30`       | Lambda timeout (seconds) |
| `lambda_memory`  | number | `256`      | Lambda memory (MB)       |

## State Management

For team use, configure remote state in `versions.tf`:

```hcl
terraform {
  backend "s3" {
    bucket = "my-tfstate-bucket"
    key    = "visual-serverless-app/terraform.tfstate"
    region = "us-east-1"
  }
}
```
