# Payments Risk Monitoring System - Changelog

## 1. Changelog Overview

This document records significant application changes,
new functionality, defect corrections, testing results,
and documentation updates throughout the development
of the Payments Risk Monitoring System.

Changes are organized by application version to support
development history, release management, and future
application maintenance.

## 2. Version 1.0 - Core Risk Monitoring

**Development Status:** Implementation, testing, and
documentation complete.

**Release Status:** Academic submission complete.
Version 1.0.0 successfully released and verified.

**Public Portfolio Status:** Approved for public sharing
by Harvard CS50. GitHub repository publicly accessible
and successfully verified.

**Public Publication Date:** December 16, 2026.

**Academic Submission Date:** December 16, 2026.

**Final Project Grade:** 100%.

**CS50P Course Completion Date:** December 16, 2026.

**Release Date:** December 16, 2026.

**Release Tag:** v1.0.0

**Final Verification Date:** December 13, 2026.

### Added

#### Project Foundation

- Established the initial project directory structure.
- Created the primary Python application in project.py.
- Created test_project.py for automated unit testing.
- Created requirements.txt for dependency management.
- Established the project documentation directory.
- Defined business requirements and functional requirements.
- Established the Version 1.0 application scope.

#### Synthetic Data

- Created merchants.csv for synthetic merchant account data.
- Created transactions.csv for synthetic transaction data.
- Created chargebacks.csv for synthetic chargeback data.
- Established merchant ID as the shared identifier
  connecting all three datasets.
- Included active and suspended merchant accounts.
- Included approved and declined transaction records.
- Created synthetic activity supporting multiple
  risk classification scenarios.

#### Data Retrieval and Organization

- Implemented reusable CSV retrieval functionality.
- Implemented dictionary-based CSV record processing.
- Implemented active merchant filtering.
- Implemented merchant-specific transaction grouping.
- Implemented merchant-specific chargeback grouping.
- Implemented dictionary-based retrieval of associated
  merchant activity.
- Implemented empty list defaults for merchants without
  associated transaction or chargeback records.

#### Risk Monitoring

- Implemented large transaction monitoring.
- Implemented monthly processing volume monitoring.
- Implemented dollar-based chargeback ratio monitoring.
- Implemented rolling 30-calendar-day evaluation windows.
- Implemented calendar-month processing volume calculations.
- Implemented approved transaction filtering.
- Implemented Boolean risk indicator results.
- Implemented minimum chargeback percentage and dollar
  threshold requirements.
- Implemented division-by-zero protection.

#### Risk Classification

- Implemented distinct risk indicator classification.
- Implemented High, Medium, and Low risk classifications.
- Implemented classification of combined risk indicators.
- Implemented exclusion of merchants without qualifying
  risk indicators.

#### Review Queue Management

- Implemented consolidated merchant review generation.
- Implemented one review per qualifying merchant during
  each application execution.
- Implemented review creation timestamps.
- Implemented in-memory review queue storage.
- Implemented numerical risk priority mapping.
- Implemented secondary timestamp-based sorting.
- Implemented risk-based review queue prioritization.

#### Terminal Reporting

- Implemented command-line risk review reporting.
- Implemented application title and review count display.
- Implemented merchant ID and business name display.
- Implemented risk classification display.
- Implemented comma-separated risk indicator formatting.
- Implemented human-readable timestamp formatting.
- Implemented empty review queue reporting.
- Added visual separators to improve terminal readability.

#### Evaluation Date Selection

- Implemented configurable evaluation date input.
- Implemented current system date as the default.
- Implemented evaluation date validation.
- Implemented repeated prompting for invalid date input.
- Enabled historical processing activity evaluation.
- Enabled repeatable date-based testing scenarios.

#### Error Handling and Data Validation

- Implemented missing CSV file exception handling.
- Implemented required CSV column validation.
- Implemented dynamic error messages identifying
  missing files and required columns.
- Implemented handling of completely empty CSV files.
- Implemented reusable monetary amount validation.
- Implemented positive underwriting threshold validation.
- Implemented rejection of negative monetary amounts.
- Implemented rejection of non-finite monetary values.
- Implemented rejection of invalid and missing
  monetary values.
- Implemented reusable date validation.
- Implemented transaction timestamp validation.
- Implemented chargeback date validation.
- Implemented upfront dataset validation.
- Implemented fail-fast termination for invalid
  source data.

### Changed

- Expanded the CSV retrieval function to accept
  required column names as an additional parameter.
- Updated monitoring functions to accept a configurable
  evaluation date rather than relying directly on
  the current system date.
- Centralized monetary conversion and validation
  within reusable validation functions.
- Centralized underwriting threshold validation
  through function composition.
- Replaced repeated date parsing logic with a
  reusable date validation function.
- Updated the application workflow to validate all
  loaded monetary and date values before merchant
  filtering and risk evaluation.
- Updated technical documentation to reflect actual
  implementation decisions.

### Fixed

- Corrected positional argument ordering when calling
  the risk classification function.
- Corrected execution order and indentation issues
  affecting review queue creation.
- Removed an unnecessary outer print() statement
  that displayed an implicit None return value
  after terminal report generation.
- Corrected automated test function naming issues.
- Corrected dictionary key references within
  automated testing scenarios.
- Corrected expected data structures used in
  review queue sorting tests.

All documented defects were corrected during
development and subsequent testing.

### Testing

#### Manual Testing

Completed manual testing of:

- CSV retrieval and required column validation.
- Missing CSV file handling.
- Active merchant filtering.
- Merchant-specific record grouping.
- Risk monitoring rules.
- Risk classification.
- Consolidated review creation.
- Review queue prioritization.
- Terminal report generation.
- Empty review queue behavior.
- Evaluation date selection.
- Monetary validation.
- Underwriting threshold validation.
- Transaction timestamp validation.
- Chargeback date validation.
- Application integration.
- Regression behavior following implementation changes.

#### Automated Testing

Implemented eight automated test functions using pytest.

| Function Tested | Scenarios | Passed | Failed |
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

**Automated Scenario Success Rate:** 100%

Testing included:

- Boundary value testing.
- Negative testing.
- Boolean combination testing.
- Date boundary testing.
- Empty dataset testing.
- Financial threshold testing.
- Risk severity and timestamp sorting.

The automated scenario success rate represents the
results of the documented test scenarios and does
not represent comprehensive application code coverage.

Detailed testing results, methodology, requirements
traceability, and known limitations are maintained
in TEST_PLAN.md.

#### Final Release Verification

Final release verification was completed on
December 13, 2026.

- Verified all 12 required project files and the
  project directory structure.
- Confirmed pytest as the only external Python
  dependency.
- Removed the temporary empty.csv testing file.
- Successfully executed the application using
  December 8, 2026, as the evaluation date.
- Confirmed the expected three merchant reviews.
- Verified High, Medium, and Low risk classifications.
- Confirmed correct risk-based review queue prioritization.
- Successfully executed the final automated regression
  test suite.
- Confirmed all eight automated test functions passed,
  covering 67 documented test scenarios.
- Confirmed no unresolved failures within the
  executed test scenarios.

**Final Application Verification:** Passed.

**Final Regression Testing:** Passed.

**Release Readiness:** Approved for final submission
preparation.

### Documentation

Created and maintained the following project documents:

- REQUIREMENTS.md - Business requirements, functional
  requirements, project objectives, and application scope.
- DESIGN.md - System architecture, technology stack,
  data structures, application workflow, function design,
  error handling, and technical design decisions.
- TEST_PLAN.md - Testing methodology, manual and automated
  testing results, requirements traceability, and known
  testing limitations.
- ROADMAP.md - Proposed future development phases and
  long-term application objectives.
- CHANGELOG.md - Application development and release history.
- README.md - Project overview, application functionality,
  installation and execution instructions, automated
  testing results, technical design decisions, known
  limitations, future development plans, and AI
  assistance acknowledgment.

All six project documentation files have been completed
for the Version 1.0 submission.

The application demonstration video was recorded,
reviewed, exported, and uploaded on December 16, 2026.

**Demonstration Video:** https://youtu.be/fnWBnJwFokM

**Video Duration:** 2 minutes and 55 seconds.

**Documentation Status:** Complete for CS50P submission.

### Known Limitations

- CSV-based source data storage.
- No persistent review storage.
- No historical review lifecycle management.
- Limited risk monitoring rule coverage.
- No persistent historical risk indicator correlation.
- No chargeback monitoring rule for merchants with
  zero approved processing volume.
- Floating-point monetary precision limitations.
- Incomplete data integrity validation.
- Redundant monetary and date validation.
- Command-line interface only.
- No analyst ownership or assignment functionality.
- No service level agreement monitoring.
- No management approval workflows.
- No authentication or role-based access controls.
- No production-scale performance or security testing.

These limitations are documented in DESIGN.md and
TEST_PLAN.md and may be addressed through future
development phases.

### Release Preparation

The following checklist tracks completion of the
Version 1.0 release preparation, academic submission,
and portfolio publication activities.

#### Completed Activities

- [x] Complete README.md.
- [x] Perform final application verification.
- [x] Confirm automated regression testing results.
- [x] Verify project files and directory structure.
- [x] Remove temporary testing files.
- [x] Create a pre-submission project backup.
- [x] Prepare the application demonstration script.
- [x] Record the application demonstration video.
- [x] Complete demonstration video quality assurance.
- [x] Verify compliance with the three-minute video limit.
- [x] Export the demonstration video in 1080p.
- [x] Upload the demonstration video to YouTube.
- [x] Add the demonstration video URL to README.md.
- [x] Verify demonstration video accessibility.
- [x] Update release preparation documentation.
- [x] Complete the CS50P final project submission form.
- [x] Submit the application using submit50.
- [x] Verify academic submission results.
- [x] Verify course completion and certificate eligibility.
- [x] Create an independent GitHub portfolio repository.
- [x] Configure repository documentation and .gitignore.
- [x] Verify portfolio repository contents and accessibility.
- [x] Finalize the Version 1.0 release status and date.
- [x] Create the initial GitHub release.
- [x] Confirm academic honesty requirements for
      portfolio publication.
- [x] Change GitHub repository visibility to public.
- [x] Verify public repository, source code,
      documentation, release, and demonstration video
      accessibility.
- [x] Create a final archival project backup.
- [x] Configure GitHub repository topics and
      demonstration video link.

**Release Readiness:** Version 1.0.0 successfully
released, publicly accessible, verified, and archived.

All development, testing, documentation, academic
submission, release publication, and project closeout
activities have been completed.

**Project Status:** Version 1.0.0 Complete.

**Project Closeout Date:** December 16, 2026.

## 3. Future Releases

Future application releases will be documented
as additional functionality is implemented,
tested, and prepared for release.

Proposed future enhancements are maintained
separately in ROADMAP.md.

Planned functionality will not be recorded as
completed development until implementation and
verification have occurred.

## 4. Changelog Maintenance

Each future release should document applicable
changes using the following categories:

- Added.
- Changed.
- Fixed.
- Removed.
- Security.
- Testing.
- Documentation.
- Known Limitations.

Release entries should include the application
version, release date, and significant changes
introduced during the development cycle.

The changelog will be maintained throughout the
application's continued development.
