#!/usr/bin/env bash
# Integration tests against a live deployed API endpoint
# Usage: ./tests/integration_test.sh https://YOUR_API_ID.execute-api.us-east-1.amazonaws.com/dev

set -e

BASE_URL="${1:?Usage: $0 <api-base-url>}"
PASS=0
FAIL=0
USER_ID=""

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

pass() { echo -e "${GREEN}✓ $1${NC}"; ((PASS++)); }
fail() { echo -e "${RED}✗ $1${NC}"; ((FAIL++)); }

echo "Running integration tests against: $BASE_URL"
echo "----------------------------------------------"

# 1. List users (expect 200)
STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/users")
[ "$STATUS" = "200" ] && pass "GET /users returns 200" || fail "GET /users returns $STATUS"

# 2. Create user (expect 201)
RESPONSE=$(curl -s -X POST "$BASE_URL/users" \
  -H "Content-Type: application/json" \
  -d '{"name":"Integration Tester","email":"itest@example.com"}')
STATUS=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print('201' if 'userId' in d else '0')" 2>/dev/null || echo "0")
USER_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('userId',''))" 2>/dev/null)
[ "$STATUS" = "201" ] && pass "POST /users creates user" || fail "POST /users failed: $RESPONSE"

# 3. Get user by ID
if [ -n "$USER_ID" ]; then
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/users/$USER_ID")
  [ "$STATUS" = "200" ] && pass "GET /users/$USER_ID returns 200" || fail "GET /users/$USER_ID returns $STATUS"
fi

# 4. Update user
if [ -n "$USER_ID" ]; then
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" -X PUT "$BASE_URL/users/$USER_ID" \
    -H "Content-Type: application/json" \
    -d '{"name":"Updated Tester"}')
  [ "$STATUS" = "200" ] && pass "PUT /users/$USER_ID returns 200" || fail "PUT /users/$USER_ID returns $STATUS"
fi

# 5. Get non-existent user (expect 404)
STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/users/nonexistent-id-12345")
[ "$STATUS" = "404" ] && pass "GET /users/nonexistent returns 404" || fail "GET /users/nonexistent returns $STATUS"

# 6. Delete user
if [ -n "$USER_ID" ]; then
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" -X DELETE "$BASE_URL/users/$USER_ID")
  [ "$STATUS" = "200" ] && pass "DELETE /users/$USER_ID returns 200" || fail "DELETE /users/$USER_ID returns $STATUS"
fi

echo "----------------------------------------------"
echo -e "Results: ${GREEN}$PASS passed${NC}, ${RED}$FAIL failed${NC}"
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
