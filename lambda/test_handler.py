"""Unit tests for Lambda handler - all CRUD routes and error scenarios."""
import json
import pytest
from unittest.mock import MagicMock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['DYNAMODB_TABLE'] = 'test-table'

with patch('boto3.resource') as mock_resource:
    mock_table = MagicMock()
    mock_resource.return_value.Table.return_value = mock_table
    import handler
    import db


def make_event(method, path, path_params=None, body=None, query=None):
    return {
        'httpMethod': method,
        'path': path,
        'pathParameters': path_params,
        'queryStringParameters': query,
        'body': json.dumps(body) if body else None
    }


class TestGetAllUsers:
    def test_returns_list(self):
        handler.table.scan.return_value = {'Items': [{'userId': '1', 'name': 'Alice'}], 'Count': 1}
        result = handler.lambda_handler(make_event('GET', '/users'), {})
        assert result['statusCode'] == 200
        assert json.loads(result['body'])['count'] == 1

    def test_empty_list(self):
        handler.table.scan.return_value = {'Items': [], 'Count': 0}
        result = handler.lambda_handler(make_event('GET', '/users'), {})
        assert result['statusCode'] == 200
        assert json.loads(result['body'])['items'] == []


class TestGetUser:
    def test_returns_user(self):
        handler.table.get_item.return_value = {'Item': {'userId': 'abc', 'name': 'Bob'}}
        result = handler.lambda_handler(make_event('GET', '/users/abc', path_params={'userId': 'abc'}), {})
        assert result['statusCode'] == 200
        assert json.loads(result['body'])['userId'] == 'abc'

    def test_not_found(self):
        handler.table.get_item.return_value = {}
        result = handler.lambda_handler(make_event('GET', '/users/xxx', path_params={'userId': 'xxx'}), {})
        assert result['statusCode'] == 404


class TestCreateUser:
    def test_creates_user(self):
        handler.table.put_item.return_value = {}
        result = handler.lambda_handler(make_event('POST', '/users', body={'name': 'Carol', 'email': 'carol@test.com'}), {})
        assert result['statusCode'] == 201
        body = json.loads(result['body'])
        assert 'userId' in body

    def test_missing_required_field(self):
        result = handler.lambda_handler(make_event('POST', '/users', body={'name': 'NoEmail'}), {})
        assert result['statusCode'] == 400

    def test_invalid_email(self):
        result = handler.lambda_handler(make_event('POST', '/users', body={'name': 'X', 'email': 'bad-email'}), {})
        assert result['statusCode'] == 400


class TestDeleteUser:
    def test_deletes_user(self):
        handler.table.delete_item.return_value = {}
        result = handler.lambda_handler(make_event('DELETE', '/users/abc', path_params={'userId': 'abc'}), {})
        assert result['statusCode'] == 200

    def test_cors_headers_present(self):
        handler.table.delete_item.return_value = {}
        result = handler.lambda_handler(make_event('DELETE', '/users/abc', path_params={'userId': 'abc'}), {})
        assert result['headers']['Access-Control-Allow-Origin'] == '*'


class TestUnknownRoute:
    def test_returns_404(self):
        result = handler.lambda_handler(make_event('PATCH', '/unknown'), {})
        assert result['statusCode'] == 404
