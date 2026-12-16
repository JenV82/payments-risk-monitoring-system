# Payments Risk Monitoring System - Test Plan

**Version:** 1.0
**Author:** Jennifer Van Oster
**Date:** December 13, 2026
**Testing Status:** Planned Testing Completed

## 1. Testing Overview

Testing was conducted to verify that Version 1.0 of the Payments Risk
Monitoring System operates according to its defined functional requirements
and business rules.

The testing process included both manual testing and automated unit testing
using synthetic merchant, transaction, and chargeback data.

Testing focused on the following application components:

- CSV file retrieval and required column validation.
- Monetary amount and underwriting threshold validation.
- Date validation and evaluation date selection.
- Active merchant filtering.
- Large transaction monitoring.
- Monthly processing volume monitoring.
- Chargeback ratio monitoring.
- Risk classification and correlation of distinct risk indicators.
- Review queue creation, prioritization, and display.
- Error handling and application behavior under invalid input conditions.

Testing was conducted throughout application development to identify defects,
verify corrections, and confirm that previously implemented functionality
continued to operate as expected.

The scope of testing was limited to the approved Version 1.0 functional
requirements. Functionality identified for future releases was excluded.

## 2. Testing Objectives

The primary objective of testing was to verify that the Payments Risk
Monitoring System accurately identifies, classifies, and prioritizes
merchant processing risk according to the defined business rules.

The specific testing objectives were to:

- Verify that required CSV files are successfully retrieved and contain
  the required data columns.
- Verify that invalid monetary amounts, underwriting thresholds, and
  dates are identified and handled appropriately.
- Confirm that only active merchant accounts are evaluated for risk.
- Confirm that only approved transactions contribute to processing
  volume calculations.
- Verify that each risk monitoring rule applies its defined monetary,
  percentage, and date thresholds correctly.
- Verify that distinct risk indicators are combined to determine the
  appropriate risk classification.
- Confirm that merchants without qualifying risk indicators do not
  generate reviews.
- Verify that only one consolidated review is created per qualifying
  merchant during each application execution.
- Confirm that reviews are prioritized by risk severity and ordered
  chronologically within the same risk classification.
- Verify that the application handles empty datasets and zero
  processing volume appropriately within the tested scenarios.
- Confirm that previously implemented functionality continues to
  operate correctly following application changes.

## 3. Testing Environment

All development and testing activities were conducted within the CS50
GitHub Codespaces development environment.

### Development and Testing Tools

| Component | Technology |
| --- | --- |
| Programming Language | Python 3.15.3 |
| Operating System | Linux |
| Development Environment | GitHub Codespaces |
| Code Editor | Visual Studio Code |
| Automated Testing Framework | pytest 9.2.0 |
| Data Storage | CSV files |
| Application Interface | Command-line terminal |
| Documentation Format | Markdown |

### Application and Testing Files

- `project.py` - Main application and supporting functions.
- `test_project.py` - Automated unit tests.
- `requirements.txt` - External Python package dependencies.
- `merchants.csv` - Synthetic merchant account data.
- `transactions.csv` - Synthetic transaction processing data.
- `chargebacks.csv` - Synthetic chargeback data.

### Test Data

All merchant, transaction, and chargeback records used during testing
were synthetic and created specifically for this project.

No actual merchant information, customer information, payment card
information, or proprietary employer data was used.

Automated unit tests utilized independently constructed Python
dictionaries and lists to isolate individual application functions
from the CSV datasets.

Fixed evaluation dates and timestamps were used where applicable to
ensure consistent and reproducible test results.

### Test Execution

Automated tests were executed from the project root directory using:

`pytest test_project.py`

Manual application testing was performed using:

`python project.py`

Individual functions were also tested independently through the
Python command-line interface.

## 4. Testing Methodology

Testing was performed incrementally throughout the development process.
Individual application components were tested following implementation,
and previously tested functionality was re-evaluated following changes.

The following testing methodologies were utilized:

### 4.1 Manual Testing

Manual testing was performed by executing the application and individual
functions, modifying synthetic data, and comparing actual results
against expected results.

Manual testing was used to verify application workflows, terminal
output, CSV retrieval, error handling, and integration between
application components.

### 4.2 Automated Unit Testing

Automated unit tests were developed using the pytest framework to
verify individual application functions independently.

Eight automated test functions were developed, covering 67 individual
test scenarios.

Assertions were used to compare actual function return values against
expected results. Expected exceptions were verified using
`pytest.raises()`.

### 4.3 Boundary Value Analysis

Boundary value analysis was used to verify application behavior at,
immediately below, and immediately above selected business rule
thresholds.

Boundary testing included:

- Large transaction monetary thresholds.
- Monthly processing volume thresholds.
- Chargeback monetary and percentage thresholds.
- Rolling 30-day evaluation windows.
- Calendar month processing boundaries.
- Zero-value monetary amounts.

### 4.4 Negative Testing

Negative testing was performed to verify that the application
appropriately handles invalid or unexpected input conditions.

Negative testing included:

- Missing CSV files.
- Missing required CSV columns.
- Invalid and missing monetary values.
- Negative and non-finite monetary values.
- Invalid underwriting thresholds.
- Invalid and missing dates.
- Invalid evaluation date input.

### 4.5 Integration Testing

Manual integration testing was performed to verify that individual
application components operate together correctly.

Integration testing included CSV retrieval, data validation, merchant
filtering, risk rule evaluation, risk classification, review queue
creation, prioritization, and terminal display.

### 4.6 Regression Testing

Regression testing was performed following application modifications
to confirm that previously verified functionality continued to
operate as expected.

Regression testing included re-executing the application following
code changes, restoring modified synthetic data, and executing the
automated test suite following the addition of new tests.

### 4.7 Boolean Truth Table Testing

Truth table testing was used to verify the risk classification
function against all eight possible combinations of the three
Boolean risk indicators.

This methodology verified that individual and combined risk
indicators produced the expected Low, Medium, High, or no-review
classification.

### 4.8 Test Isolation

Automated tests utilized independently constructed data structures
rather than relying on the application's CSV datasets.

Individual test scenarios controlled relevant input variables to
isolate the behavior being evaluated and reduce the likelihood of
unrelated conditions influencing test results.

## 5. Manual Testing Results

Manual testing was conducted throughout application development to
verify individual functions, application workflows, business rule
implementation, and error handling.

### 5.1 Application Workflow Verification

The application was executed using the synthetic CSV datasets and
an evaluation date of December 8, 2026.

The following results were expected and successfully observed:

| Merchant ID | Business Name | Expected Risk | Actual Risk | Result |
| --- | --- | --- | --- | --- |
| 1004 | Front Range Outfitters | High | High | Pass |
| 1003 | Rocky Mountain Handyman | Medium | Medium | Pass |
| 1002 | Elevate Cloud | Low | Low | Pass |
| 1001 | Summit Fitness | No Review | No Review | Pass |
| 1005 | Mountain Mysteries Adventure Park | Excluded | Excluded | Pass |

The application successfully generated three consolidated merchant
reviews and displayed them in descending order of risk severity.

The suspended merchant account was excluded from risk evaluation,
and the active merchant without qualifying risk indicators did not
generate a review.

### 5.2 Evaluation Date Testing

| Test Scenario | Expected Behavior | Result |
| --- | --- | --- |
| Valid evaluation date | Generate expected review queue | Pass |
| Invalid calendar date | Display error and prompt again | Pass |
| Invalid text input | Display error and prompt again | Pass |
| Blank input | Use current system date | Pass |
| Date preceding synthetic activity | Display empty review queue | Pass |

All five evaluation date testing scenarios passed.

### 5.3 CSV Retrieval and Column Validation

Manual testing verified the following conditions:

- Successful retrieval of valid CSV files.
- Appropriate error handling when a required CSV file was missing.
- Successful validation of complete CSV column headers.
- Detection of a missing required column.
- Detection and alphabetical reporting of multiple missing columns.
- Detection of missing required columns in an empty CSV file.

All six CSV retrieval and column validation scenarios passed.

### 5.4 Monetary Data Validation

Manual testing included independent function testing and application
integration testing.

The following conditions were evaluated:

- Valid positive monetary amounts.
- Valid zero-dollar monetary amounts.
- Invalid text values.
- Empty monetary values.
- Missing monetary values represented by None.
- Negative monetary amounts.
- Non-finite values, including NaN and positive or negative infinity.
- Valid positive underwriting thresholds.
- Zero-dollar underwriting thresholds.
- Negative underwriting thresholds.
- Invalid underwriting threshold values.
- Invalid transaction amounts within the CSV dataset.
- Invalid approved average transaction thresholds.
- Invalid approved monthly processing volume thresholds.
- Invalid monetary data associated with declined transactions.
- Invalid underwriting data associated with suspended merchants.
- Successful application execution following restoration of valid data.

All 19 documented monetary validation testing scenarios passed.

### 5.5 Date Validation

Independent date validation testing included:

- Valid transaction timestamps.
- Valid chargeback received dates.
- Invalid calendar days.
- Invalid calendar months.
- Invalid transaction hours.
- Incorrect date formats.
- Invalid text values.
- Empty date values.
- Missing date values represented by None.

Application integration testing included:

- Successful execution using valid synthetic data.
- Detection of an invalid transaction calendar date.
- Detection of an invalid chargeback calendar month.
- Detection of an invalid transaction timestamp associated with
  a suspended merchant.
- Successful application execution following restoration of valid data.

All 14 date validation testing scenarios passed, consisting of nine
independent function tests and five integration tests.

### 5.6 Defect Resolution and Regression Testing

Defects identified during development were corrected and the affected
functionality was retested.

Examples of resolved defects included:

| Defect | Corrective Action | Result |
| --- | --- | --- |
| Incorrect risk classification argument order | Corrected positional argument sequence | Resolved |
| Incorrect review queue creation execution order | Corrected indentation and execution sequence | Resolved |
| Empty review queue display behavior | Added explicit return following empty queue output | Resolved |

Regression testing confirmed that previously verified functionality
continued to operate as expected following these corrections and
subsequent data validation enhancements.

### 5.7 Manual Testing Summary

All documented manual testing scenarios produced their expected
results following defect correction and regression testing.

Detailed implementation-specific testing results and design
limitations are also maintained in `DESIGN.md`.

Manual testing provided verification of application workflows and
integration behavior beyond the individual functions covered by
the automated unit test suite.

## 6. Automated Testing Results

Automated unit testing was completed on December 13, 2026, using
the pytest testing framework.

Eight automated test functions were implemented in `test_project.py`,
covering 67 individual test scenarios.

### 6.1 Automated Testing Summary

| Application Function | Test Scenarios | Passed | Failed |
| --- | ---: | ---: | ---: |
| validate_amount() | 9 | 9 | 0 |
| validate_threshold() | 4 | 4 | 0 |
| validate_date() | 9 | 9 | 0 |
| check_large_transaction() | 8 | 8 | 0 |
| check_monthly_volume() | 9 | 9 | 0 |
| check_chargeback_ratio() | 18 | 18 | 0 |
| classify_risk() | 8 | 8 | 0 |
| sort_reviews() | 2 | 2 | 0 |
| **Total** | **67** | **67** | **0** |

### 6.2 Monetary Amount Validation

The `test_validate_amount()` function verified:

- Valid positive monetary amounts.
- Valid zero-dollar monetary amounts.
- Invalid text values.
- Empty values.
- Missing values represented by None.
- Negative monetary amounts.
- NaN values.
- Positive infinity.
- Negative infinity.

**Result:** 9 of 9 scenarios passed.

### 6.3 Underwriting Threshold Validation

The `test_validate_threshold()` function verified:

- Valid positive underwriting thresholds.
- Rejection of zero-dollar thresholds.
- Rejection of negative thresholds.
- Rejection of invalid text values.

**Result:** 4 of 4 scenarios passed.

### 6.4 Date Validation

The `test_validate_date()` function verified:

- Valid transaction timestamps.
- Valid chargeback received dates.
- Invalid calendar days.
- Invalid calendar months.
- Invalid transaction hours.
- Incorrect date formats.
- Invalid text values.
- Empty date values.
- Missing date values represented by None.

**Result:** 9 of 9 scenarios passed.

### 6.5 Large Transaction Monitoring

The `test_check_large_transaction()` function verified:

- Transaction amounts immediately below the qualifying threshold.
- Transaction amounts exactly at the qualifying threshold.
- Transaction amounts immediately above the qualifying threshold.
- Exclusion of declined transactions.
- Inclusion of transactions on the first day of the rolling
  30-day evaluation window.
- Exclusion of transactions preceding the evaluation window.
- Exclusion of future-dated transactions.
- Behavior when no transactions exist.

**Result:** 8 of 8 scenarios passed.

### 6.6 Monthly Processing Volume Monitoring

The `test_check_monthly_volume()` function verified:

- Processing volume immediately below the qualifying threshold.
- Processing volume exactly at the qualifying threshold.
- Processing volume immediately above the qualifying threshold.
- Accumulation of multiple approved transactions.
- Exclusion of declined transactions.
- Inclusion of transactions on the first day of the calendar month.
- Exclusion of transactions from the preceding calendar month.
- Exclusion of future-dated transactions.
- Behavior when no transactions exist.

**Result:** 9 of 9 scenarios passed.

### 6.7 Chargeback Ratio Monitoring

The `test_check_chargeback_ratio()` function verified:

- Chargeback amounts and ratios below both qualifying thresholds.
- Chargeback amounts and ratios exactly at both thresholds.
- Satisfaction of the monetary threshold without satisfying
  the percentage threshold.
- Satisfaction of the percentage threshold without satisfying
  the monetary threshold.
- Chargeback amounts and ratios exceeding both thresholds.
- Accumulation of multiple transactions and chargebacks.
- Independent verification of processing volume accumulation.
- Exclusion of declined transactions.
- Inclusion of chargebacks on the first day of the rolling
  30-day evaluation window.
- Exclusion of chargebacks preceding the evaluation window.
- Exclusion of future-dated chargebacks.
- Inclusion of transactions on the first day of the rolling
  30-day evaluation window.
- Exclusion of transactions preceding the evaluation window.
- Exclusion of future-dated transactions.
- Behavior when no chargebacks exist.
- Behavior when no transactions exist.
- Behavior when neither transactions nor chargebacks exist.
- Behavior when processing volume equals zero.

**Result:** 18 of 18 scenarios passed.

### 6.8 Risk Classification

The `test_classify_risk()` function verified all eight possible
combinations of the three Boolean risk indicators.

| Large Transaction | Monthly Volume | Chargeback Ratio | Expected Classification | Result |
| --- | --- | --- | --- | --- |
| False | False | False | None | Pass |
| True | False | False | Low | Pass |
| False | True | False | Low | Pass |
| False | False | True | Medium | Pass |
| True | True | False | Medium | Pass |
| True | False | True | High | Pass |
| False | True | True | High | Pass |
| True | True | True | High | Pass |

**Result:** 8 of 8 scenarios passed.

### 6.9 Review Queue Sorting

The `test_sort_reviews()` function verified:

- Prioritization by risk severity and chronological ordering
  within the same risk classification.
- Correct handling of an empty review queue.

**Result:** 2 of 2 scenarios passed.

### 6.10 Final Automated Testing Results

The complete automated test suite was executed using:

`pytest test_project.py`

Final results:

- Automated test functions collected: 8
- Automated test functions passed: 8
- Automated test functions failed: 0
- Individual test scenarios passed: 67
- Individual test scenarios failed: 0
- Planned automated testing pass rate: 100%

The automated test suite exceeds the CS50P final project minimum
requirement of testing three additional application functions.

The 100% pass rate represents successful execution of the defined
test scenarios and does not imply 100% source code coverage or
exhaustive verification of all possible application behaviors.

## 7. Requirements Traceability

Requirements traceability was established to connect the functional
requirements defined in `REQUIREMENTS.md` to their corresponding
application components and testing activities.

The Requirements Traceability Matrix (RTM) provides a record of
how each functional requirement was verified.

### 7.1 Requirements Traceability Matrix

| Requirement ID | Functional Requirement | Application Functions | Testing Method | Result |
| --- | --- | --- | --- | --- |
| FR-001 | Merchant data retrieval and active account filtering | retrieve(), validate_monetary_data(), filter_active() | Manual and automated supporting tests | Pass |
| FR-002 | Transaction data retrieval and validation | retrieve(), validate_monetary_data(), validate_date_data(), group_by_merchant() | Manual and automated supporting tests | Pass |
| FR-003 | Chargeback data retrieval and ratio calculation | retrieve(), validate_monetary_data(), validate_date_data(), group_by_merchant(), check_chargeback_ratio() | Manual and automated | Pass |
| FR-004 | Risk monitoring rule evaluation | check_large_transaction(), check_monthly_volume(), check_chargeback_ratio() | Manual and automated | Pass |
| FR-005 | Risk indicator correlation and classification | classify_risk(), main() | Manual and automated | Pass |
| FR-006 | Review queue creation and prioritization | main(), sort_reviews() | Manual and automated | Pass |
| FR-007 | Review queue display | display_reviews() | Manual | Pass |

### 7.2 Supporting Validation Functions

The following supporting functions were implemented and tested
to strengthen application reliability and data integrity:

| Application Function | Purpose | Testing Method | Result |
| --- | --- | --- | --- |
| validate_amount() | Validate monetary amounts | Manual and automated | Pass |
| validate_threshold() | Validate underwriting thresholds | Manual and automated | Pass |
| validate_date() | Validate transaction and chargeback dates | Manual and automated | Pass |
| validate_monetary_data() | Validate monetary data across CSV datasets | Manual integration | Pass |
| validate_date_data() | Validate dates across CSV datasets | Manual integration | Pass |
| get_evaluation_date() | Retrieve and validate user-selected evaluation dates | Manual | Pass |

### 7.3 Requirements Verification Summary

- Total Version 1.0 functional requirements: 7
- Functional requirements evaluated through testing: 7
- Functional requirements meeting expected behavior in tested scenarios: 7
- Functional requirements with unresolved failures in executed tests: 0

All seven functional requirements were evaluated through manual
testing, automated testing, or a combination of both.

Supporting validation functions provided additional verification
of data integrity and application error handling.

### 7.4 Traceability Scope

Requirements traceability was limited to the approved Version 1.0
functional requirements and implemented application behavior.

Risk classification was verified using distinct risk indicators
identified during the current application execution and their
applicable evaluation windows.

Persistent historical risk indicator tracking and correlation
across multiple application executions were excluded from
Version 1.0.

Requirements identified for future releases were excluded from
the current verification results and will require additional
implementation and testing.

Successful requirements verification represents the results of
the executed test scenarios and does not establish exhaustive
verification of every possible application behavior.

## 8. Known Testing Limitations

Testing was limited to the approved scope, architecture, and
functional requirements of Version 1.0.

Although all documented test scenarios passed, the following
testing and implementation limitations remain.

### 8.1 Test Coverage

- Automated testing focused on eight individual application
  functions.
- Formal source code coverage measurements were not performed.
- Application integration and end-to-end workflows were tested
  manually rather than through automated integration tests.
- Not every possible input combination or application execution
  path was evaluated.
- Identical review creation timestamps were not independently
  tested.

### 8.2 Synthetic Data Limitations

- Testing was performed exclusively using synthetic merchant,
  transaction, and chargeback data.
- Production payment processing data was not used.
- Large-scale datasets and high-volume transaction environments
  were not evaluated.
- Application performance, scalability, and resource utilization
  were not formally measured.

### 8.3 Monetary Calculation Limitations

- Monetary calculations utilize Python floating-point values.
- Floating-point precision may introduce rounding discrepancies
  under certain calculation conditions.
- Exhaustive monetary precision and extreme-value testing were
  not performed.
- Chargeback ratio calculations return False when qualifying
  processing volume equals zero.
- A separate monitoring rule for chargebacks received without
  recent processing activity is deferred to a future release.

### 8.4 Data Validation Limitations

- CSV validation verifies the presence of required column headers
  but does not detect duplicate column headers.
- Duplicate merchant, transaction, and chargeback identifiers
  are not independently validated.
- Referential integrity between CSV datasets is not enforced.
- Account status and authorization status values are not
  independently validated against a defined list of valid values.
- Date validation may accept single-digit month or day values
  despite the documented date format.
- Invalid monetary or date values may prevent application
  execution even when associated with excluded merchant accounts
  or declined transactions.

### 8.5 Risk Monitoring and Review Limitations

- Risk indicators are evaluated using the current application
  execution and their applicable evaluation windows.
- Historical risk indicators are not persistently stored.
- Monthly processing volume is evaluated within the current
  calendar month relative to the selected evaluation date.
- Previously triggered monthly volume indicators are not retained
  across calendar month boundaries for historical correlation.
- Review queues are recreated during each application execution.
- Review creation timestamps represent the current execution
  rather than the original occurrence of a risk indicator.
- Persistent review history and review lifecycle management
  are outside the scope of Version 1.0.

### 8.6 Environment and Compatibility Limitations

- Testing was performed within the CS50 GitHub Codespaces
  Linux development environment.
- Compatibility with other operating systems and Python
  versions was not formally verified.
- Security, penetration, concurrency, and production deployment
  testing were not performed.

### 8.7 Future Testing Considerations

Future application releases should incorporate additional
testing as functionality and technical architecture expand.

Potential testing enhancements include:

- Automated integration and end-to-end testing.
- Formal source code coverage analysis.
- Database integrity and relationship testing.
- Monetary precision testing using decimal-based calculations.
- Performance, scalability, and load testing.
- Historical risk indicator correlation testing.
- Review lifecycle and service-level agreement testing.
- Authentication and authorization testing.
- Security and vulnerability testing.
- Cross-platform compatibility testing.

These limitations and future testing considerations do not
represent unresolved failures within the executed test suite.

They establish the boundaries of current verification and
identify opportunities for future application development
and quality assurance.

## 9. Testing Conclusion

Testing of Version 1.0 of the Payments Risk Monitoring System was
completed on December 13, 2026.

The application was evaluated through manual testing, automated unit
testing, integration testing, boundary value analysis, negative
testing, and regression testing.

### 9.1 Final Testing Summary

| Testing Metric | Result |
| --- | --- |
| Planned Automated Test Functions | 8 |
| Automated Test Functions Passed | 8 |
| Automated Test Functions Failed | 0 |
| Individual Automated Test Scenarios | 67 |
| Individual Automated Test Scenarios Passed | 67 |
| Individual Automated Test Scenarios Failed | 0 |
| Automated Testing Pass Rate | 100% |
| Functional Requirements Evaluated | 7 of 7 |
| Unresolved Failures in Executed Tests | 0 |
| Planned Testing Status | Complete |

### 9.2 Application Verification

Testing demonstrated that the application successfully performs
the following functions within the evaluated scenarios:

- Retrieves and validates synthetic CSV datasets.
- Identifies invalid monetary values, underwriting thresholds,
  and dates.
- Evaluates active merchant accounts.
- Applies the three defined risk monitoring rules.
- Combines distinct qualifying risk indicators to determine
  merchant risk classifications.
- Generates consolidated merchant reviews.
- Prioritizes reviews according to risk severity and
  chronological order.
- Displays the prioritized review queue through the
  command-line interface.
- Handles the tested invalid input and empty data conditions.

### 9.3 Release Readiness

All planned automated test functions and documented manual testing
scenarios produced their expected results following defect
resolution and regression testing.

The application has satisfied the planned testing objectives
within the evaluated Version 1.0 scenarios.

Version 1.0 is considered ready to proceed to final documentation,
release preparation, and final application verification before
submission as the CS50P final project.

Known testing and implementation limitations remain documented
and will inform future development activities.

This testing conclusion does not constitute certification of
production readiness or exhaustive verification of all possible
application behaviors.

### 9.4 Continuous Improvement

The automated test suite established during Version 1.0 provides
a foundation for future regression testing as the application
continues to evolve.

Future releases will require additional testing corresponding
to new functional requirements, architectural changes, and
expanded application capabilities.

Testing documentation will be maintained alongside application
development to support traceability, reliability, maintainability,
and continuous improvement.
