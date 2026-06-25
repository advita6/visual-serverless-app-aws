# API Reference

Base URL: `https://{api-id}.execute-api.{region}.amazonaws.com/{stage}`

## Authentication

Currently open (no auth). To add authentication, configure an API Gateway Authorizer with AWS Cognito User Pools or a Lambda Authorizer.

---

## Users

### List All Users

`GET /users`

**Response 200**
```json
[
  {
    "userId": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "createdAt": "2024-01-15T10:30:00Z",
    "updatedAt": "2024-01-15T10:30:00Z"
  }
]
```

---

### Get User by ID

`GET /users/{userId}`

**Path Parameters**

| Parameter | Type   | Required | Description |
|-----------|--------|----------|-------------|
| userId    | string | Yes      | User UUID   |

**Response 200**
```json
{
  "userId": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "createdAt": "2024-01-15T10:30:00Z",
  "updatedAt": "2024-01-15T10:30:00Z"
}
```

**Response 404**
```json
{ "message": "User 550e8400 not found" }
```

---

### Create User

`POST /users`

**Request Body**
```json
{
  "name": "Bob Smith",
  "email": "bob@example.com"
}
```

**Response 201**
```json
{
  "userId": "generated-uuid",
  "name": "Bob Smith",
  "email": "bob@example.com",
  "createdAt": "2024-01-15T11:00:00Z",
  "updatedAt": "2024-01-15T11:00:00Z"
}
```

---

### Update User

`PUT /users/{userId}`

**Request Body** (any subset of user fields)
```json
{ "email": "new-email@example.com" }
```

**Response 200** — returns updated user object.

---

### Delete User

`DELETE /users/{userId}`

**Response 200**
```json
{ "message": "User 550e8400 deleted" }
```

---

## Error Codes

| Code | Meaning              |
|------|----------------------|
| 400  | Bad request / missing param |
| 404  | Resource not found   |
| 500  | Internal server error |
