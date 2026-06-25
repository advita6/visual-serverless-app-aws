.PHONY: help deploy-cfn deploy-cdk-ts deploy-cdk-py deploy-tf destroy test-lambda test-cdk lint fmt

STAGE ?= dev
REGION ?= us-east-1
STACK_NAME ?= visual-serverless-app-stack

help:
	@echo "Available targets:"
	@echo "  deploy-cfn       Deploy using CloudFormation"
	@echo "  deploy-cdk-ts    Deploy using CDK TypeScript"
	@echo "  deploy-cdk-py    Deploy using CDK Python"
	@echo "  deploy-tf        Deploy using Terraform"
	@echo "  destroy-cfn      Destroy CloudFormation stack"
	@echo "  test-lambda      Run Lambda unit tests"
	@echo "  test-cdk         Run CDK TypeScript tests"
	@echo "  lint             Lint all code"
	@echo "  fmt              Format all code"

deploy-cfn:
	aws cloudformation deploy \
		--template-file cloudformation/cloudformation.yaml \
		--stack-name $(STACK_NAME)-$(STAGE) \
		--parameter-overrides Stage=$(STAGE) \
		--capabilities CAPABILITY_IAM \
		--region $(REGION)

deploy-cdk-ts:
	cd cdk-typescript && npm install && cdk deploy --require-approval never

deploy-cdk-py:
	cd cdk-python && pip install -r requirements.txt && cdk deploy --require-approval never

deploy-tf:
	cd terraform && terraform init && terraform apply -var="stage=$(STAGE)" -auto-approve

destroy-cfn:
	aws cloudformation delete-stack \
		--stack-name $(STACK_NAME)-$(STAGE) \
		--region $(REGION)

destroy-tf:
	cd terraform && terraform destroy -var="stage=$(STAGE)" -auto-approve

test-lambda:
	cd lambda && pip install -r requirements-dev.txt && pytest test_handler.py -v

test-cdk:
	cd cdk-typescript && npm install && npm test

lint:
	cd lambda && flake8 . --max-line-length=120
	cd cdk-typescript && npx eslint lib/ --ext .ts
	cd terraform && terraform validate

fmt:
	cd lambda && black .
	cd terraform && terraform fmt -recursive
