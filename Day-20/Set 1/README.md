# Payments Service

A Python-based payment management system designed to manage payment records and validate refund requests.

## Features
- Payment record management
- Payment status checking
- Refund validation
- Input validation
- Unit testing
- Error handling

## Technology Stack
- Python
- Git
- GitLab
- Unittest

## Project Structure
- payments/ - Payment-related modules
- tests/ - Unit test cases
- README.md - Project documentation
- .gitignore - Files excluded from Git tracking

## Running Tests

Execute:

python -m unittest discover -s tests -v

## Refund Validation Testing

Test scenarios:
1. Successful refund request.
2. Zero refund amount.
3. Negative refund amount.
4. Refund amount exceeding payment amount.
5. Refund request for failed payment.
6. Invalid refund data type.
7. Boolean refund amount.
8. Missing payment record.

## Payment Status Management

The payment model supports checking whether a transaction was successful.

Refund requests are checked against payment eligibility and amount limits.
