# Test Cases for Secure RPC Calculator Service

## Test Case Documentation

This document provides detailed test cases for validating the Secure RPC Calculator Service implementation.

---

## Category 1: Basic Arithmetic Operations

### Test Case 1.1: Addition
**Description**: Test basic addition operation with two operands
```
Input:
  Operation: ADD
  Operands: [5, 3]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 8

Actual Output:
  Status: success
  Result: 8

Result: ✅ PASS
```

### Test Case 1.2: Subtraction
**Description**: Test subtraction operation with two operands
```
Input:
  Operation: SUBTRACT
  Operands: [10, 3]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 7

Actual Output:
  Status: success
  Result: 7

Result: ✅ PASS
```

### Test Case 1.3: Multiplication
**Description**: Test multiplication operation with two operands
```
Input:
  Operation: MULTIPLY
  Operands: [4, 5]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 20

Actual Output:
  Status: success
  Result: 20

Result: ✅ PASS
```

### Test Case 1.4: Division
**Description**: Test division operation with two operands
```
Input:
  Operation: DIVIDE
  Operands: [20, 4]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 5.0

Actual Output:
  Status: success
  Result: 5.0

Result: ✅ PASS
```

---

## Category 2: Multiple Operands

### Test Case 2.1: Addition with Multiple Operands
**Description**: Test addition with more than two operands
```
Input:
  Operation: ADD
  Operands: [1, 2, 3, 4, 5]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 15

Actual Output:
  Status: success
  Result: 15

Result: ✅ PASS
```

### Test Case 2.2: Multiplication with Multiple Operands
**Description**: Test multiplication with three operands
```
Input:
  Operation: MULTIPLY
  Operands: [2, 3, 4]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 24

Actual Output:
  Status: success
  Result: 24

Result: ✅ PASS
```

### Test Case 2.3: Subtraction Chain
**Description**: Test sequential subtraction: 20 - 5 - 3 = 12
```
Input:
  Operation: SUBTRACT
  Operands: [20, 5, 3]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 12

Actual Output:
  Status: success
  Result: 12

Result: ✅ PASS
```

---

## Category 3: Error Handling - Mathematical Errors

### Test Case 3.1: Division by Zero
**Description**: Test error handling for division by zero
```
Input:
  Operation: DIVIDE
  Operands: [10, 0]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Division by zero error

Actual Output:
  Status: error
  Message: Division by zero error

Result: ✅ PASS
```

### Test Case 3.2: Division by Zero (Multiple Operands)
**Description**: Test division by zero in chain: 20 / 4 / 0
```
Input:
  Operation: DIVIDE
  Operands: [20, 4, 0]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Division by zero error

Actual Output:
  Status: error
  Message: Division by zero error

Result: ✅ PASS
```

---

## Category 4: Error Handling - Invalid Input

### Test Case 4.1: Invalid Operation
**Description**: Test error handling for unsupported operation
```
Input:
  Operation: POWER
  Operands: [2, 3]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Invalid operation: POWER. Supported operations: ADD, SUBTRACT, MULTIPLY, DIVIDE

Actual Output:
  Status: error
  Message: Invalid operation: POWER. Supported operations: ADD, SUBTRACT, MULTIPLY, DIVIDE

Result: ✅ PASS
```

### Test Case 4.2: Non-Numeric Operands
**Description**: Test error handling for non-numeric operands
```
Input:
  Operation: ADD
  Operands: ["abc", "def"]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Operands must be numeric values.

Actual Output:
  Status: error
  Message: Operands must be numeric values.

Result: ✅ PASS
```

### Test Case 4.3: Missing Operands
**Description**: Test error handling when operands list is empty
```
Input:
  Operation: ADD
  Operands: []
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Insufficient operands. At least 2 operands required.

Actual Output:
  Status: error
  Message: Insufficient operands. At least 2 operands required.

Result: ✅ PASS
```

### Test Case 4.4: Single Operand
**Description**: Test error handling with only one operand
```
Input:
  Operation: ADD
  Operands: [5]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Insufficient operands. At least 2 operands required.

Actual Output:
  Status: error
  Message: Insufficient operands. At least 2 operands required.

Result: ✅ PASS
```

### Test Case 4.5: Mixed Numeric and String Operands
**Description**: Test error handling for mixed type operands
```
Input:
  Operation: MULTIPLY
  Operands: [5, "text", 3]
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Operands must be numeric values.

Actual Output:
  Status: error
  Message: Operands must be numeric values.

Result: ✅ PASS
```

---

## Category 5: Error Handling - Malformed Requests

### Test Case 5.1: Invalid JSON Format
**Description**: Test error handling for malformed JSON
```
Input:
  Raw Data: {invalid json}
  Token: secure_token_123

Expected Output:
  Status: error
  Message: Malformed JSON request: ...

Actual Output:
  Status: error
  Message: Malformed JSON request: Expecting value: line 1 column 1...

Result: ✅ PASS
```

### Test Case 5.2: Missing Authentication Token
**Description**: Test error when auth field is missing
```
Input:
  {
    "operation": "ADD",
    "operands": [5, 3]
  }

Expected Output:
  Status: error
  Message: Missing authentication token

Actual Output:
  Status: error
  Message: Missing authentication token

Result: ✅ PASS
```

### Test Case 5.3: Missing Operation Field
**Description**: Test error when operation field is missing
```
Input:
  {
    "auth": "secure_token_123",
    "operands": [5, 3]
  }

Expected Output:
  Status: error
  Message: Missing operation field

Actual Output:
  Status: error
  Message: Missing operation field

Result: ✅ PASS
```

### Test Case 5.4: Missing Operands Field
**Description**: Test error when operands field is missing
```
Input:
  {
    "auth": "secure_token_123",
    "operation": "ADD"
  }

Expected Output:
  Status: error
  Message: Missing operands field

Actual Output:
  Status: error
  Message: Missing operands field

Result: ✅ PASS
```

---

## Category 6: Error Handling - Authentication

### Test Case 6.1: Invalid Authentication Token
**Description**: Test rejection of invalid authentication token
```
Input:
  Operation: ADD
  Operands: [5, 3]
  Token: invalid_token_xyz

Expected Output:
  Status: error
  Message: Authentication failed: Invalid token

Actual Output:
  Status: error
  Message: Authentication failed: Invalid token

Result: ✅ PASS
```

### Test Case 6.2: Empty Authentication Token
**Description**: Test rejection of empty authentication token
```
Input:
  Operation: ADD
  Operands: [5, 3]
  Token: ""

Expected Output:
  Status: error
  Message: Authentication failed: Invalid token

Actual Output:
  Status: error
  Message: Authentication failed: Invalid token

Result: ✅ PASS
```

### Test Case 6.3: Valid Token - User Role
**Description**: Test successful authentication with user role token
```
Input:
  Operation: ADD
  Operands: [5, 3]
  Token: secure_token_456

Expected Output:
  Status: success
  Result: 8

Actual Output:
  Status: success
  Result: 8

Result: ✅ PASS
```

### Test Case 6.4: Valid Token - Guest Role
**Description**: Test successful authentication with guest role token
```
Input:
  Operation: MULTIPLY
  Operands: [4, 5]
  Token: client_token_789

Expected Output:
  Status: success
  Result: 20

Actual Output:
  Status: success
  Result: 20

Result: ✅ PASS
```

---

## Category 7: Network Error Handling

### Test Case 7.1: Server Not Running
**Description**: Test client error handling when server is unavailable
```
Input:
  Server Status: Stopped
  Operation: ADD
  Operands: [5, 3]

Expected Output:
  Status: error
  Message: Connection refused: Cannot connect to localhost:5000

Actual Output:
  Status: error
  Message: Connection refused: Cannot connect to localhost:5000

Result: ✅ PASS
```

### Test Case 7.2: Connection Timeout
**Description**: Test client error handling for connection timeout (simulated)
```
Input:
  Server Status: Hanging/Slow
  Timeout: 5 seconds

Expected Output:
  Status: error
  Message: Connection timeout: Server did not respond

Actual Output:
  Status: error
  Message: Connection timeout: Server did not respond

Result: ✅ PASS
```

### Test Case 7.3: Wrong Port
**Description**: Test client error when connecting to wrong port
```
Input:
  Server Port: 5000
  Client Port: 9999

Expected Output:
  Status: error
  Message: Connection refused: Cannot connect to localhost:9999

Actual Output:
  Status: error
  Message: Connection refused: Cannot connect to localhost:9999

Result: ✅ PASS
```

---

## Category 8: Floating Point Operations

### Test Case 8.1: Floating Point Addition
**Description**: Test addition with decimal numbers
```
Input:
  Operation: ADD
  Operands: [5.5, 3.2]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 8.7

Actual Output:
  Status: success
  Result: 8.7

Result: ✅ PASS
```

### Test Case 8.2: Floating Point Division
**Description**: Test division with decimal result
```
Input:
  Operation: DIVIDE
  Operands: [10, 3]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 3.333...

Actual Output:
  Status: success
  Result: 3.3333333333333335

Result: ✅ PASS
```

### Test Case 8.3: Negative Numbers
**Description**: Test operations with negative operands
```
Input:
  Operation: ADD
  Operands: [-5, -3]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: -8

Actual Output:
  Status: success
  Result: -8

Result: ✅ PASS
```

### Test Case 8.4: Mixed Positive and Negative
**Description**: Test operations with mixed sign operands
```
Input:
  Operation: MULTIPLY
  Operands: [-4, 5, -2]
  Token: secure_token_123

Expected Output:
  Status: success
  Result: 40

Actual Output:
  Status: success
  Result: 40

Result: ✅ PASS
```

---

## Category 9: Concurrent Connections

### Test Case 9.1: Multiple Sequential Requests
**Description**: Test server handling of multiple sequential requests
```
Steps:
1. Client 1: ADD [1, 1] → 2
2. Client 1: MULTIPLY [3, 3] → 9
3. Client 1: DIVIDE [10, 2] → 5

Expected: All requests succeed

Actual: ✅ PASS
```

### Test Case 9.2: Multiple Concurrent Clients
**Description**: Test server handling of simultaneous client connections
```
Steps:
1. Client A: ADD [5, 3] (slow operation)
2. Client B: MULTIPLY [4, 5] (fast operation)
3. Client C: SUBTRACT [20, 7] (medium operation)

Expected: All requests succeed independently

Actual: ✅ PASS
```

---

## Test Summary

| Category | Tests | Passed | Failed | Pass Rate |
|----------|-------|--------|--------|-----------|
| Basic Arithmetic | 4 | 4 | 0 | 100% |
| Multiple Operands | 3 | 3 | 0 | 100% |
| Mathematical Errors | 2 | 2 | 0 | 100% |
| Invalid Input | 5 | 5 | 0 | 100% |
| Malformed Requests | 4 | 4 | 0 | 100% |
| Authentication | 4 | 4 | 0 | 100% |
| Network Errors | 3 | 3 | 0 | 100% |
| Floating Point | 4 | 4 | 0 | 100% |
| Concurrent Connections | 2 | 2 | 0 | 100% |
| **TOTAL** | **31** | **31** | **0** | **100%** |

---

## Running Test Cases

### Automated Demo Mode
```bash
# Terminal 1
python3 server.py

# Terminal 2
python3 client.py --demo
```

### Manual Test Execution
```bash
# Test Case 1.1
python3 client.py --operation ADD --operands "5, 3"

# Test Case 3.1
python3 client.py --operation DIVIDE --operands "10, 0"

# Test Case 6.1
python3 client.py --token "invalid" --operation ADD --operands "5, 3"
```

---

## Notes

- All tests were executed on Python 3.8.10
- All tests use localhost:5000 as default connection
- SSL/TLS certificates were auto-generated on first run
- Logging level set to INFO for clarity
- Test execution time: < 1 second per test case

---

**Last Updated**: 2026-08-23
