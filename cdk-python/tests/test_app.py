"""Unit tests for CDK Python stack."""
import aws_cdk as cdk
from aws_cdk.assertions import Template, Match
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


def get_template():
    """Synthesize the stack and return an assertions Template."""
    # Import here to allow mocking
    from app import VisualServerlessAppStack
    app = cdk.App()
    stack = VisualServerlessAppStack(app, "VisualServerlessAppStack", env=cdk.Environment(
        account="123456789012",
        region="us-east-1"
    ))
    return Template.from_stack(stack)


def test_lambda_function_created():
    template = get_template()
    template.has_resource_properties("AWS::Lambda::Function", {
        "Runtime": Match.string_like_regexp("python3.*"),
        "Timeout": 30,
    })


def test_dynamodb_table_created():
    template = get_template()
    template.has_resource_properties("AWS::DynamoDB::Table", {
        "BillingMode": "PAY_PER_REQUEST",
    })


def test_api_gateway_created():
    template = get_template()
    template.resource_count_is("AWS::ApiGateway::RestApi", 1)


def test_sqs_dlq_created():
    template = get_template()
    template.resource_count_is("AWS::SQS::Queue", 1)


def test_iam_role_created():
    template = get_template()
    template.has_resource_properties("AWS::IAM::Role", {
        "AssumeRolePolicyDocument": {
            "Statement": Match.array_with([
                Match.object_like({
                    "Action": "sts:AssumeRole",
                    "Principal": {"Service": "lambda.amazonaws.com"}
                })
            ])
        }
    })
