# DAY 20 – GIT ASSIGNMENT REPORT
## Set 1 – Payments Service

**Submitted by:** Divyasree T.  
**Training:** Hexaware Python Training – Batch 3  
**Assignment:** Day 20 – Git  
**Repository:** Payments-Service

---

## 1. Introduction

This assignment focuses on understanding and implementing Git version control concepts through a real-world Payments Service scenario.

The assignment demonstrates repository management, branching, merging, merge conflict resolution, stashing, hotfix handling, and commit recovery using Git reflog.

## 2. Project Structure

```text
Payments-Service/
│
├── payments/
│   ├── __init__.py
│   ├── payment.py
│   └── refund_validator.py
│
├── tests/
│   └── test_refund.py
│
├── README.md
└── .gitignore
```

## 3. Implementation Details

### 3.1 Payment Management

Implemented a Payment class with the following functionalities:

- Store payment ID, amount, and payment status.
- Retrieve payment details.
- Check payment status.
- Verify successful payments.
- Validate payment amounts.

### 3.2 Refund Validation

Implemented refund validation with the following checks:

- Verify whether the payment exists.
- Allow refunds only for successful payments.
- Validate the refund amount data type.
- Reject zero and negative refund amounts.
- Prevent refunds exceeding the original payment amount.

### 3.3 Unit Testing

Created unit tests to validate refund functionality.

The test scenarios include:

1. Valid refund.
2. Zero refund amount.
3. Refund exceeding the original payment.
4. Refund for failed payment.
5. String refund amount.
6. Boolean refund amount.
7. Missing payment.
8. Negative refund amount.

**Test execution command:**

```bash
python -m unittest discover -s tests -v
```

**Result:** All 8 unit tests passed successfully.

## 4. Git Operations Performed

### Task 1 – Repository Initialization

- Created and initialized the Payments Service Git repository.
- Added project files.
- Configured `.gitignore`.
- Created commits for project documentation, payment model, refund validation, and unit tests.

### Task 2 – Branching and Merge Request

- Created a feature branch named `feature/refund-validation`.
- Implemented refund validation enhancements.
- Added unit tests for invalid refund scenarios.
- Created a merge request to merge the feature branch into `main`.
- Reviewed the changes and merged the feature into `main`.

### Task 3 – Branch Management

Worked with separate branches for development activities and maintained independent commits.

### Task 4 – Merge Conflict Resolution

- Created two developer branches:
  - `developer-a/payment-updates`
  - `developer-b/payment-updates`
- Modified common project files in both branches.
- Merged the branches into `main`.
- Identified conflicts in README.md, payment.py, and refund_validator.py.
- Manually resolved the conflicts by combining the required changes.
- Committed the resolved changes and verified the application through unit tests.

### Task 5 – Stashing and Hotfix

- Created the `feature/payment-notifications` branch.
- Started implementing payment notification documentation.
- Used `git stash` to temporarily save unfinished changes.
- Switched to the `main` branch and implemented a payment amount validation hotfix.
- Committed and pushed the hotfix.
- Returned to the feature branch and restored the saved changes using `git stash pop`.
- Committed the restored notification documentation.

### Task 6 – Git Reflog Recovery

- Created a recovery demonstration file.
- Committed the file to the `recovery-demo` branch.
- Simulated accidental commit removal using `git reset --hard HEAD~1`.
- Inspected previous HEAD positions using `git reflog`.
- Recovered the deleted commit using its commit hash.
- Verified that the recovery file and commit history were restored.

## 5. Testing and Verification

The following verification activities were performed:

- Executed all 8 unit tests successfully.
- Verified refund validation scenarios.
- Checked merge conflict resolution.
- Verified the hotfix implementation.
- Confirmed successful Git reflog recovery.
- Checked repository commit history and branch details.

## 6. Git Concepts Learned

- Repository initialization and commit management.
- Branch creation and switching.
- Feature branch workflow.
- Merge requests.
- Merge conflict identification and resolution.
- Git stash and stash pop.
- Hotfix implementation.
- Git reset and reflog-based recovery.
- Unit testing after code changes.

## 7. Conclusion

The Day 20 Git assignment provided practical experience in managing a collaborative software development workflow using Git.

Through the Payments Service scenario, I gained hands-on experience in branching, merging, conflict resolution, stashing, hotfix management, and recovering deleted commits using Git reflog.

All 8 unit tests passed successfully, and the Git operations were performed to demonstrate effective version control practices.
