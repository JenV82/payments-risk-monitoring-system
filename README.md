# Payments Risk Monitoring System

**Version:** 1.0

**Developer:** Jennifer Van Oster

**Course:** Harvard CS50's Introduction to Programming with Python (CS50P)

#### Video Demo: https://youtu.be/fnWBnJwFokM

#### Description:

## Project Overview

The Payments Risk Monitoring System is a Python-based
application designed to identify, classify, and prioritize
potential financial risk associated with merchant payment
processing activity.

The application combines my professional experience in
payments risk management, underwriting, and fraud prevention
with the programming and software engineering concepts
developed throughout Harvard's CS50P course.

The project represents the foundational version of a
larger simulated payments risk management platform that
I intend to continue developing as my technical education
progresses.

All merchant, transaction, and chargeback information
used within the application is synthetic. No confidential
merchant information, actual customer payment information,
or proprietary employer data is used.

## Business Problem

Payments risk analysts are responsible for identifying
potentially risky merchant processing activity while
managing competing investigative priorities.

When multiple risk indicators are identified across
merchant accounts, higher-risk activity may become
difficult to distinguish from lower-risk activity.

The Payments Risk Monitoring System addresses this
problem by evaluating merchant processing activity
against defined monitoring rules, classifying qualifying
risk indicators, and generating a prioritized review queue.

The application provides greater visibility into
higher-risk merchant activity and supports consistent
risk classification.

## Core Functionality

Version 1.0 implements the following functionality:

- CSV-based data retrieval.
- Required column validation.
- Monetary amount validation.
- Underwriting threshold validation.
- Transaction and chargeback date validation.
- Active merchant filtering.
- Merchant-specific record grouping.
- Configurable evaluation dates.
- Three independent risk monitoring rules.
- Distinct risk indicator classification.
- Consolidated merchant review generation.
- Risk-based review queue prioritization.
- Command-line reporting.
- Manual and automated testing.

## Risk Monitoring Rules

### Large Transaction Monitoring

Identifies approved transactions reaching or exceeding
three times the merchant's approved average transaction
amount within a rolling 30-calendar-day evaluation window.

A qualifying large transaction indicator independently
represents Low risk.

### Monthly Processing Volume Monitoring

Identifies merchants whose cumulative approved processing
volume reaches or exceeds three times their approved
monthly processing volume.

The evaluation period begins on the first day of the
evaluation date's calendar month and ends on the
evaluation date.

A qualifying monthly processing volume indicator
independently represents Low risk.

### Chargeback Ratio Monitoring

Calculates a dollar-based chargeback ratio using
approved transaction amounts and chargeback amounts
within the same rolling 30-calendar-day evaluation
window.

A chargeback risk indicator is generated when both
of the following conditions are met:

- The chargeback ratio is at least 1%.
- Total chargeback amounts are at least $500.

A qualifying chargeback ratio indicator independently
represents Medium risk.

The monitoring thresholds are project-defined business
requirements rather than universal payment industry
standards.

## Risk Classification

Risk classifications are determined using distinct
qualifying risk indicators.

| Large Transaction | Monthly Volume | Chargeback Ratio | Risk Level |
| --- | --- | --- | --- |
| No | No | No | No Review |
| Yes | No | No | Low |
| No | Yes | No | Low |
| No | No | Yes | Medium |
| Yes | Yes | No | Medium |
| Yes | No | Yes | High |
| No | Yes | Yes | High |
| Yes | Yes | Yes | High |

Repeated occurrences of the same monitoring indicator
do not independently increase risk severity.

Each qualifying merchant receives one consolidated
review containing all identified risk indicators.

## Review Queue Prioritization

Generated reviews are prioritized in the following order:

1. High-risk reviews.
2. Medium-risk reviews.
3. Low-risk reviews.

Within each risk severity level, reviews are sorted
by creation timestamp, oldest first.

Each generated review contains:

- Merchant identification number (MID).
- Business name (DBA).
- Assigned risk classification.
- Qualifying risk indicators.
- Review creation date and time.

## Technology Stack

### Programming Language

- Python

### Python Standard Library

- csv
- datetime
- math
- sys

### External Dependencies

- pytest

### Development Tools

- Visual Studio Code
- GitHub Codespaces
- Markdown

### Data Storage

- CSV files
- In-memory Python data structures

## Project Structure

```text
project/
├── project.py
├── test_project.py
├── requirements.txt
├── README.md
├── merchants.csv
├── transactions.csv
├── chargebacks.csv
└── docs/
    ├── REQUIREMENTS.md
    ├── DESIGN.md
    ├── TEST_PLAN.md
    ├── ROADMAP.md
    └── CHANGELOG.md
```

## Project File Descriptions

### project.py

Contains the primary application logic, including
the main() function and supporting functions for
data retrieval, validation, risk monitoring,
classification, review prioritization, and reporting.

### test_project.py

Contains eight automated test functions implemented
using pytest.

The automated tests evaluate monetary validation,
date validation, risk monitoring thresholds,
evaluation window boundaries, risk classification,
and review queue sorting.

### requirements.txt

Identifies external Python package dependencies
required by the project.

The only external dependency in Version 1.0 is pytest,
which is used for automated testing.

### merchants.csv

Contains synthetic merchant account information,
including merchant identification numbers, business
names, merchant category codes, underwriting risk
levels, approved processing parameters, and account
statuses.

### transactions.csv

Contains synthetic transaction information, including
transaction identifiers, merchant identifiers,
transaction timestamps, simulated customer identifiers,
transaction amounts, authorization statuses, and
simulated verification results.

### chargebacks.csv

Contains synthetic chargeback information, including
chargeback identifiers, original transaction identifiers,
merchant identifiers, received dates, chargeback amounts,
and reason codes.

### docs/REQUIREMENTS.md

Documents the business problem, project objectives,
target users, functional requirements, application
scope, and future enhancement considerations.

### docs/DESIGN.md

Documents the system architecture, technology stack,
data structures, application workflow, function
design, error handling, and technical design decisions.

### docs/TEST_PLAN.md

Documents testing methodology, manual and automated
testing results, requirements traceability, and
known testing limitations.

### docs/ROADMAP.md

Documents proposed future development phases and
the long-term application vision.

### docs/CHANGELOG.md

Documents significant application changes, implemented
functionality, defect corrections, testing results,
and release preparation activities.

## Installation

Python must be installed before running the application.

Navigate to the project directory and install the
external testing dependency:

```bash
python -m pip install -r requirements.txt
```

The core application uses Python standard library
modules and does not require additional external
packages to execute.

## Running the Application

From the project directory, execute:

```bash
python project.py
```

The application will prompt the user to enter an
evaluation date in YYYY-MM-DD format.

Pressing Enter without providing a date defaults
to the current system date.

To reproduce the primary synthetic demonstration
scenario, enter:

```text
2026-12-08
```

The application will retrieve and validate the
synthetic datasets, evaluate qualifying merchant
activity, and display the prioritized review queue.

## Example Results

Using the supplied synthetic datasets and an
evaluation date of December 8, 2026, the application
generates three merchant reviews.

| Merchant ID | Business Name | Risk Level | Risk Indicators |
| --- | --- | --- | --- |
| 1004 | Front Range Outfitters | High | Large Transaction, Chargeback Ratio |
| 1003 | Rocky Mountain Handyman | Medium | Chargeback Ratio |
| 1002 | Elevate Cloud | Low | Large Transaction |

Merchant 1001 does not meet any qualifying risk
conditions.

Merchant 1005 is excluded from risk monitoring
because its account status is Suspended.

## Automated Testing

Execute the automated test suite from the project
directory using:

```bash
pytest test_project.py
```

### Automated Testing Results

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

Eight automated test functions were implemented,
covering 67 documented test scenarios.

All 67 automated scenarios passed.

This success rate represents the documented test
scenarios and does not imply comprehensive code
coverage or production readiness.

Additional manual testing and integration testing
were completed throughout application development.

Detailed testing results are available in
[TEST_PLAN.md](docs/TEST_PLAN.md).

## Technical Design Decisions

### CSV-Based Data Storage

CSV files were selected to simplify initial data
storage and allow development to focus on Python
programming and risk monitoring logic before
introducing relational database integration.

### Modular Application Design

Application responsibilities were separated into
reusable functions to improve maintainability,
reduce code duplication, and support independent
testing.

### Command-Line Interface

A command-line interface was selected to prioritize
core application functionality before introducing
graphical interface development.

### Configurable Evaluation Dates

Configurable evaluation dates allow historical
processing activity to be evaluated and support
repeatable testing without modifying source code.

### Fail-Fast Data Validation

Required CSV columns, monetary values, underwriting
thresholds, transaction timestamps, and chargeback
dates are validated before risk monitoring.

Invalid source data causes controlled application
termination to reduce the likelihood of generating
misleading risk assessments.

Invalid user-entered evaluation dates allow the
user to retry without restarting the application.

### Consolidated Merchant Reviews

One consolidated review is generated per qualifying
merchant during each application execution.

This approach simplifies the initial review queue
and reduces duplicate investigative work.

### Financial Precision

Floating-point numbers were selected to simplify
initial implementation.

Future versions should evaluate Decimal or integer
cents to improve financial calculation precision.

Additional design decisions are documented in
[DESIGN.md](docs/DESIGN.md).

## Known Limitations

Version 1.0 is intentionally limited in scope.

Current limitations include:

- CSV-based source data storage.
- No persistent review storage.
- No persistent historical risk indicator correlation.
- Limited risk monitoring rule coverage.
- No separate chargeback monitoring rule for merchants
  with zero approved processing volume.
- Floating-point monetary precision limitations.
- Incomplete data integrity validation.
- Command-line interface only.
- No analyst ownership or assignment functionality.
- No service level agreement monitoring.
- No management approval workflows.
- No authentication or role-based access controls.
- No production-scale performance or security testing.

The application is intended for educational and
portfolio purposes and is not a production-ready
financial risk management system.

## Future Development

Future versions may incorporate:

- SQL and relational database integration.
- Expanded risk monitoring rules.
- Historical risk indicator correlation.
- Persistent review management.
- Analyst assignment and workload management.
- Service level agreement monitoring.
- Merchant account management.
- Simulated financial intervention workflows.
- Management approval controls.
- Graphical or web-based interfaces.
- Management dashboards.
- Artificial intelligence and machine learning.
- Cybersecurity and access controls.

Future development is separate from the Version 1.0
CS50P final project submission.

Additional information is available in
[ROADMAP.md](docs/ROADMAP.md).

## Project Documentation

- [Business and Functional Requirements](docs/REQUIREMENTS.md)
- [Technical Design](docs/DESIGN.md)
- [Test Plan and Results](docs/TEST_PLAN.md)
- [Development Roadmap](docs/ROADMAP.md)
- [Changelog](docs/CHANGELOG.md)

## Development and Learning Experience

This project provided an opportunity to apply
computer science concepts to a business problem
within an industry where I have extensive
professional experience.

Throughout development, I applied concepts including:

- Functions and modular programming.
- Lists, dictionaries, sets, and tuples.
- Conditional statements and Boolean expressions.
- Iteration and accumulation.
- CSV file input and output.
- Exception handling.
- Date and time manipulation.
- Data validation.
- Function composition.
- Custom sorting.
- Automated unit testing.
- Debugging and regression testing.
- Requirements analysis.
- Technical documentation.
- Software development lifecycle principles.

The project strengthened my understanding of how
business requirements can be translated into
structured, testable, and maintainable software.

## AI Assistance and Acknowledgments

CS50 Duck Debugger was used as an interactive programming
tutor, technical learning assistant, and documentation
assistant throughout project development.

AI assistance included:

- Business requirements organization.
- Technical design discussions.
- Programming concept explanations.
- Guided implementation exercises.
- Debugging assistance.
- Testing strategy discussions.
- Code review and feedback.
- Project documentation drafting and refinement.

I defined the business requirements using my
professional payments risk management experience,
participated in the technical design decisions,
wrote the application and test code through guided
development exercises, and executed and verified
the documented testing scenarios.

AI assistance was used to support learning,
problem-solving, and documentation rather than
replace my participation in application development.

## Developer

**Jennifer Van Oster**

Payments Risk Management Professional

CS50P Final Project

This project represents the continued development
of my technical skills and the integration of
payments industry expertise with computer science
and software engineering.
