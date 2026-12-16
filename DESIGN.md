# Payments Risk Monitoring System - Technical Design

## 1. Design Overview

Version 1.0 of the Payments Risk Monitoring System is a
terminal-based Python application that utilizes CSV files
to store synthetic merchant, transaction, and chargeback data.

The application retrieves and validates data, evaluates
active merchant processing activity, identifies qualifying
risk indicators, classifies risk levels, and generates a
prioritized review queue.

The application creates one consolidated review per qualifying
merchant during each execution. The review queue is maintained
in memory and displayed through the command-line interface.

CSV files were selected to keep the initial application
lightweight and avoid the complexity of database integration.

Future versions may incorporate a relational SQL database
to support persistent data storage, historical risk indicator
tracking, and review lifecycle management.

## 2. Technology Stack

### Programming Language and Data Storage

- Python - Primary programming language.
- CSV - Synthetic data storage format.

### Python Standard Library Modules

- csv - CSV file retrieval and dictionary-based data processing.
- datetime - Date validation, evaluation window calculations,
  and review creation timestamps.
- math - Monetary value validation using finite number detection.
- sys - Controlled application termination and error reporting.

### External Dependencies

- pytest - Automated unit testing framework.

### Development and Documentation Tools

- Visual Studio Code - Code editor and development interface.
- GitHub Codespaces - Cloud development environment.
- Markdown - Project documentation.
- Git and GitHub - Version control and intended portfolio hosting.

### Dependency Management

External Python package dependencies are documented in
`requirements.txt`.

The application utilizes Python standard library modules for
its core functionality. The only external package dependency
is pytest, which is required for automated testing.

## 3. System Architecture

### Input

The application receives synthetic data through three
CSV files:

- `merchants.csv` - Merchant account information.
- `transactions.csv` - Transaction processing information.
- `chargebacks.csv` - Chargeback information.

The application also accepts a user-selected evaluation
date through the command-line interface. If no date is
provided, the current system date is used.

### Process

The application retrieves, validates, and evaluates
synthetic merchant processing activity through the
following operations:

- Validate the presence of required CSV columns.
- Validate monetary amounts and underwriting thresholds.
- Validate transaction timestamps and chargeback dates.
- Filter merchant accounts to include only active accounts.
- Group transaction and chargeback records by merchant ID.
- Include only approved transactions in processing calculations.
- Evaluate individual transaction amounts against approved
  average transaction amounts over a rolling 30-day period.
- Evaluate calendar-month processing volume against
  approved monthly processing volume.
- Identify transactions and monthly volumes reaching
  or exceeding three times their approved parameters.
- Evaluate dollar-based chargeback ratios over a rolling
  30-day period.
- Identify chargeback ratios of at least 1% with a
  minimum total chargeback amount of $500.
- Classify risk based on distinct qualifying risk indicators
  identified during the current evaluation.
- Create one consolidated review per qualifying merchant.
- Maintain the review queue in memory.
- Prioritize reviews by risk severity, followed by
  creation date and time.

### Output

The application displays a prioritized risk review queue
through the command-line interface.

The output includes the total number of generated reviews.

Each review contains:

- Merchant identification number (MID).
- Business name (DBA).
- Assigned risk level.
- Risk indicators responsible for the review.
- Date and time the review was created.

Reviews are displayed in descending order of risk
severity, with the oldest reviews appearing first
within each risk level.

If no merchants meet the qualifying risk conditions,
the application displays a message indicating that
no merchant reviews are required.

If required files are missing or invalid data is
detected, the application displays an appropriate
error message and terminates execution.

## 4. Data Structures

The application utilizes Python lists and dictionaries
to store, organize, and process records in memory.

### Core Data Structures

- **Dictionaries:** Store the named attributes of
  individual merchant, transaction, chargeback, and
  review records.
- **Lists:** Store collections of records, risk
  indicators, and generated reviews.
- **Sets:** Identify missing required CSV columns
  through set difference operations.
- **Tuples:** Provide multiple sorting criteria for
  review queue prioritization.
- **Boolean values:** Represent whether individual
  risk monitoring rules have been triggered.
- **Date and datetime objects:** Support evaluation
  windows, date comparisons, and review timestamps.

### Data Organization

- CSV records are initially retrieved as lists of
  dictionaries using csv.DictReader().
- Merchant records remain in a list of dictionaries.
- Active merchant records are maintained in a separate
  filtered list.
- Transaction and chargeback records are organized
  into dictionaries of lists, grouped by merchant ID.
- The setdefault() method initializes missing
  dictionary entries before appending records.
- The get() method retrieves merchant-specific
  transaction and chargeback records, returning an
  empty list when no associated records exist.
- Merchant ID serves as the shared identifier
  connecting all three datasets.
- Generated reviews are maintained in a list of
  dictionaries.
- Each review contains a list of distinct qualifying
  risk indicators.
- A dictionary maps risk classifications to numeric
  priority values for review queue sorting.

### Data Processing

For loops are used to iterate through records,
evaluate merchant activity, accumulate monetary
amounts, and generate reviews.

Conditional statements and Boolean expressions
control data validation, risk rule evaluation,
and risk classification.

All application data structures are maintained in
memory during execution. Generated reviews are
not persistently stored between executions.

## 5. Application Workflow

1. Prompt the user to enter an evaluation date or use the current date.
2. Validate the evaluation date and prompt the user again if invalid.
3. Retrieve merchant, transaction, and chargeback records from their
   respective CSV files, validating required column headers during
   retrieval.
4. Validate all monetary values and approved underwriting thresholds.
5. Validate all transaction timestamps and chargeback dates.
6. Filter merchant accounts to include only active merchants.
7. Group transaction and chargeback records by merchant ID.
8. Initialize an empty review queue.
9. Evaluate each active merchant against the three risk monitoring rules:
   - Large transaction monitoring.
   - Monthly processing volume monitoring.
   - Chargeback ratio monitoring.
10. Determine the merchant's risk classification based on distinct
    qualifying risk indicators identified within their applicable
    evaluation windows.
11. Create a review entry only when at least one qualifying risk
    indicator is identified.
12. Consolidate all identified risk indicators into a single review
    per qualifying merchant.
13. Assign the current system date and time as the review creation
    timestamp.
14. Append the generated review to the in-memory review queue.
15. Sort the review queue by risk severity in the following order:
    - High.
    - Medium.
    - Low.
16. Within each risk severity level, prioritize reviews by creation
    timestamp, oldest first.
17. Display the total number of generated reviews.
18. Display the prioritized review queue in the terminal, including:
    - Merchant ID.
    - Business name (DBA).
    - Risk classification.
    - Identified risk indicators.
    - Review creation date and time.
19. Display an appropriate message if no merchant reviews are required.

### Exception Handling Workflow

If a required CSV file is missing, required columns are absent,
or invalid monetary or date values are detected, the application
displays an error message and terminates execution.

This fail-fast approach prevents the application from generating
a risk review queue using data that has failed validation.

Invalid user-entered evaluation dates are handled differently.
The application prompts the user to enter a valid date rather
than terminating execution.

## 6. Function Design

### CSV Retrieval and Column Validation — retrieve()

- Accepts a filename and a list of required column names.
- Opens the specified CSV file in read mode.
- Uses csv.DictReader() to process records as dictionaries.
- Uses set difference to identify missing required columns.
- Sorts missing column names alphabetically before displaying
  an error message.
- Terminates execution if required columns are missing.
- Handles FileNotFoundError when a required file is unavailable.
- Returns a list of dictionaries when retrieval and column
  validation are successful.
- Supports merchant, transaction, and chargeback data retrieval
  through a single reusable function.

**Design rationale:** Centralizing CSV retrieval and required
column validation reduces code duplication, simplifies
maintenance, and provides consistent error handling across
all three datasets.

Using set difference allows the application to efficiently
identify required columns that are absent from the CSV headers.

**Testing status:** All six documented manual CSV retrieval
and column validation scenarios passed.

Testing included successful file retrieval, missing files,
complete column headers, individual missing columns,
multiple missing columns, and empty CSV files.

No dedicated automated unit test was implemented for this
function in Version 1.0.

**Known limitation:** Required column validation verifies
the presence of expected headers but does not independently
detect duplicate headers or malformed record structures.

### Active Merchant Filtering — filter_active()

- Accepts a list of merchant dictionaries.
- Evaluates the account status of each merchant.
- Returns a new list containing only active merchants.
- Preserves the original merchant dataset.
- Ensures suspended and other non-active accounts
  are excluded from risk monitoring.

**Design rationale:** Separating merchant eligibility
from data retrieval allows the functions to be reused,
maintained, and tested independently.

**Testing status:** Manual integration testing confirmed
that active merchants were evaluated and suspended
merchants were excluded from risk monitoring.

No dedicated automated unit test was implemented for
this function in Version 1.0.

### Merchant Record Grouping — group_by_merchant()

- Accepts a list of transaction or chargeback dictionaries.
- Retrieves the merchant ID from each record.
- Uses setdefault() to group records by merchant ID.
- Returns a dictionary containing lists of records.
- Supports efficient retrieval of merchant-specific activity.

**Design rationale:** Grouping records by merchant ID
avoids repeatedly searching the entire dataset.
The get() method allows merchants without associated
records to be handled without raising a KeyError.

**Testing status:** Manual integration testing confirmed
that merchant-specific transaction and chargeback
records were successfully retrieved and evaluated.

No dedicated automated unit test was implemented for
this function in Version 1.0.

### Large Transaction Monitoring — check_large_transaction()

- Accepts a merchant dictionary, a list of the merchant's
  transactions, and an evaluation date.
- Calculates a threshold of three times the approved
  average transaction amount.
- Evaluates approved transactions within a rolling
  30-calendar-day window, including the evaluation date.
- Returns True if a qualifying transaction is identified.
- Returns False if no qualifying transactions are found.

**Design rationale:** Returning a Boolean prevents
multiple occurrences of the same risk indicator from
artificially increasing the merchant's risk severity.

**Testing status:** Manual integration testing passed.

Automated testing verified eight scenarios, including
threshold boundaries, declined transaction exclusion,
rolling 30-day date boundaries, future transaction
exclusion, and empty transaction lists.

All eight automated test scenarios passed.

### Monthly Processing Volume Monitoring — check_monthly_volume()

- Accepts a merchant dictionary, a list of the merchant's
  transactions, and an evaluation date.
- Calculates a threshold of three times the approved
  monthly processing volume.
- Establishes the first day of the current calendar month
  using the evaluation date.
- Includes only approved transactions occurring between
  the first day of the month and the evaluation date.
- Accumulates qualifying transaction amounts to calculate
  actual monthly processing volume.
- Returns True if the total volume meets or exceeds
  the calculated threshold.
- Returns False if the total volume is below the threshold.

**Design rationale:** Using a calendar-month date range
ensures monthly processing volume resets on the first
day of each month. Separating volume monitoring from
large transaction monitoring allows each risk indicator
to be evaluated and tested independently.

**Testing status:** Manual integration testing passed.

Automated testing verified nine scenarios, including
threshold boundaries, cumulative processing volume,
declined transaction exclusion, calendar-month
boundaries, future transaction exclusion, and empty
transaction lists.

All nine automated test scenarios passed.

### Chargeback Ratio Monitoring — check_chargeback_ratio()

- Accepts a merchant's transactions, chargebacks,
  and an evaluation date.
- Establishes a rolling 30-calendar-day window,
  including the evaluation date.
- Accumulates approved transaction amounts within
  the monitoring window.
- Accumulates chargeback amounts based on their
  received dates within the same window.
- Uses a guard clause to prevent division by zero.
- Calculates a dollar-based chargeback percentage.
- Returns True when the chargeback ratio is at least
  1% and total chargebacks are at least $500.
- Returns False when either threshold is not met.

**Design rationale:** Dollar-based chargeback monitoring
evaluates financial risk exposure. Applying both a
percentage threshold and a minimum dollar amount
reduces unnecessary risk alerts.

**Known limitation:** Merchants with zero approved
processing volume return False because their
chargeback ratio is undefined. A separate monitoring
rule will address this scenario in a future version.

**Testing status:** Manual integration testing passed.

Automated testing verified 18 scenarios, including
percentage and dollar threshold conditions, cumulative
transaction and chargeback amounts, declined transaction
exclusion, rolling 30-day date boundaries, future date
exclusion, empty datasets, and zero processing volume.

All 18 automated test scenarios passed.

Comprehensive financial precision testing remains
outside the scope of Version 1.0.

### Risk Classification — classify_risk()

- Accepts three Boolean monitoring flags.
- Evaluates risk combinations from highest to lowest
  severity.
- Returns High when a chargeback ratio flag is
  combined with either low-risk indicator.
- Returns Medium when a chargeback ratio flag occurs
  alone or both low-risk indicators are triggered.
- Returns Low when only one low-risk indicator
  is triggered.
- Returns None when no indicators are triggered.

**Design rationale:** Evaluating the highest severity
first prevents merchants with multiple risk indicators
from being incorrectly assigned a lower risk level.

**Testing status:** Manual integration testing passed.

An incorrect positional argument order was identified
and corrected during development.

Automated testing evaluated all eight possible
combinations of the three Boolean monitoring flags.

All eight automated test scenarios passed, confirming
the expected risk classification for each combination.

### Application Coordination and Review Queue Creation — main()

- Coordinates the overall application workflow.
- Retrieves the user-selected evaluation date.
- Defines required column headers for each CSV dataset.
- Coordinates CSV retrieval and upfront data validation.
- Coordinates active merchant filtering and record grouping.
- Initializes an empty review queue before evaluating
  active merchants.
- Evaluates each merchant using the three monitoring
  rules and the risk classification function.
- Excludes merchants whose risk classification is None.
- Creates a separate list of triggered monitoring
  flags for each qualifying merchant.
- Uses independent conditional statements to capture
  multiple triggered monitoring rules.
- Creates one consolidated review dictionary per
  qualifying merchant.
- Stores the following information in each review:
  - Merchant ID
  - Business name (DBA)
  - Risk level
  - Triggered monitoring flags
  - Review creation timestamp
- Appends each review dictionary to the review queue.
- Calls sort_reviews() to prioritize the generated reviews.
- Calls display_reviews() to present the final report.

**Design rationale:** A list of dictionaries allows
multiple merchant reviews to be stored and sorted
according to risk severity and creation time.

Consolidating multiple risk indicators into a single
merchant review reduces duplicate investigative work
in Version 1.0.

**Testing status:** Initial integration testing passed.
Three qualifying merchant reviews were successfully
created with the expected risk classifications,
triggered flags, and creation timestamps.

An execution order and indentation error was
identified and corrected during development.

**Known limitation:** Reviews are currently stored
in memory and are recreated each time the application
runs. Persistent review storage and historical review
tracking are reserved for future versions.

### Review Queue Prioritization — sort_reviews()

- Accepts the review queue as a list of dictionaries.
- Defines a numerical priority mapping:
  - High = 1
  - Medium = 2
  - Low = 3
- Uses Python's built-in sorted() function.
- Uses a lambda function to generate a custom
  sorting key for each review.
- Uses a nested dictionary lookup to retrieve
  the numerical risk priority.
- Uses a tuple to sort by two criteria:
  - Primary: Risk priority in ascending order.
  - Secondary: Creation timestamp in ascending order.
- Returns a new sorted list without modifying
  the original review queue.

**Design rationale:** Numerical priority mapping
ensures that reviews are ordered by business risk
rather than alphabetically. Secondary timestamp
sorting ensures that the oldest review receives
priority among reviews of equal severity.

**Testing status:** Manual integration testing confirmed
the correct High, Medium, Low ordering.

Automated testing verified two scenarios:

- Correct risk severity and secondary timestamp sorting
  using multiple reviews of equal severity.
- Correct handling of an empty review queue.

Both automated test scenarios passed.

### Terminal Report — display_reviews()

- Accepts the prioritized review queue.
- Displays the application title and total number
  of merchant reviews.
- Uses a guard clause to handle an empty review queue.
- Iterates through the prioritized list of reviews.
- Displays the merchant ID, business name, risk
  level, triggered flags, and creation timestamp.
- Uses f-strings to format individual review fields.
- Uses join() to convert the list of triggered
  flags into a comma-separated string.
- Uses strftime() to format creation timestamps
  into a human-readable date and time.
- Displays separators to improve report readability.
- Prints the report directly without returning data.

**Design rationale:** A vertically formatted terminal
report accommodates varying business name lengths
and multiple risk indicators while maintaining
readability without external formatting libraries.

**Testing status:** Initial integration testing
confirmed that all three qualifying merchant reviews
were displayed correctly in risk priority order.

An unnecessary outer print() statement was identified
and removed to prevent displaying the function's
implicit None return value.

Empty queue behavior passed manual integration
testing.

No dedicated automated unit test was implemented for
this function in Version 1.0.

### Evaluation Date Selection — get_evaluation_date()

- Prompts the user to enter an evaluation date.
- Removes surrounding whitespace using strip().
- Defaults to the current system date when the
  user presses Enter without entering a date.
- Uses strptime() to convert user input into a
  datetime object.
- Uses date() to return only the date component.
- Uses exception handling to catch ValueError
  when an invalid date is entered.
- Repeats the prompt until valid input is received.
- Returns a date object to main().

**Design rationale:** A configurable evaluation date
allows users to evaluate historical processing
activity without modifying the application source
code and supports repeatable testing.

**Testing status:** All five manual test scenarios
passed, including valid input, invalid calendar
dates, invalid text, default date selection,
and empty review queue behavior.

**Known limitation:** Single-digit months and days
are accepted by strptime() despite the displayed
YYYY-MM-DD format.

### validate_amount()

- Accepts a monetary value as an argument.
- Converts the value into a float.
- Handles ValueError and TypeError exceptions.
- Rejects negative and non-finite monetary amounts.
- Allows zero-dollar amounts.
- Returns the validated numeric amount.

**Design rationale:** Centralizing monetary validation
provides consistent financial data handling and reduces
duplicated validation logic.

**Testing status:** All nine manual function testing
scenarios and all nine automated test scenarios passed.

### validate_threshold()

- Accepts an underwriting threshold as an argument.
- Reuses validate_amount() through function composition.
- Rejects zero-dollar underwriting thresholds.
- Returns the validated positive numeric amount.

**Design rationale:** Reusing validate_amount() through
function composition avoids duplicating monetary
validation logic while enforcing the additional
requirement that underwriting thresholds must be
greater than zero.

**Testing status:** All four manual function testing
scenarios and all four automated test scenarios passed.

### validate_monetary_data()

- Accepts the merchant, transaction, and chargeback datasets.
- Validates all merchant underwriting thresholds.
- Validates all transaction and chargeback amounts.
- Executes before merchant filtering and risk evaluation.
- Terminates the application if invalid monetary data is detected.
- Does not modify or return the datasets.

**Design rationale:** Upfront dataset validation prevents
invalid monetary values from reaching the risk monitoring
process, regardless of merchant account status or
transaction authorization status.

**Testing status:** All six documented manual monetary
validation integration and regression scenarios passed.

No dedicated automated unit test was implemented for
this function in Version 1.0.

### validate_date()

**Purpose:** Validates and converts a supplied date or timestamp into a Python date object using the specified date format.

**Parameters:**
- `value`: The date or timestamp requiring validation.
- `date_format`: The expected format of the supplied value.

**Return Value:** A Python date object when validation is successful.

**Error Handling:** Catches `ValueError` and `TypeError` exceptions. If validation fails, the application terminates gracefully and displays an error message identifying the invalid value and expected date format.

**Design Rationale:** Centralizes date validation and conversion logic into a reusable function, reducing duplicated code and providing consistent error handling across the application.

**Testing status:** All nine manual function testing
scenarios and all nine automated test scenarios passed.

### validate_date_data()

**Purpose:** Validates all transaction timestamps and chargeback dates before risk monitoring begins.

**Parameters:**
- `transactions`: A list of dictionaries containing transaction records.
- `chargebacks`: A list of dictionaries containing chargeback records.

**Return Value:** None.

**Processing Logic:**
- Iterates through all transaction records and validates their `transaction_datetime` values.
- Iterates through all chargeback records and validates their `received_date` values.
- Calls `validate_date()` to perform individual date validation.

**Design Rationale:** Implements upfront, fail-fast validation across all loaded records, regardless of merchant account status or transaction authorization status. This prevents malformed date values from reaching the risk monitoring process.

**Testing status:** All five documented manual date
validation integration and regression scenarios passed.

No dedicated automated unit test was implemented for
this function in Version 1.0.

## 7. Error Handling and Data Validation

### Missing CSV Files

The retrieve() function uses exception handling to detect missing CSV files. If a required file cannot be located, the application catches the FileNotFoundError exception and terminates gracefully using sys.exit().

The error message dynamically identifies the missing filename. This prevents the application from generating inaccurate risk assessments based on incomplete datasets.

### Monetary Data Validation

The application validates all monetary fields before
merchant filtering and risk evaluation.

Monetary validation rejects invalid numeric strings,
missing values, negative amounts, and non-finite
numbers, including NaN and positive or negative infinity.

Underwriting thresholds must be strictly greater than
zero, while transaction and chargeback amounts may
equal zero.

The application follows a fail-fast approach to prevent
risk assessments from being generated using invalid
financial data.

### Manual Monetary Validation Testing Results

- Valid monetary amounts: Passed
- Zero-dollar monetary amounts: Passed
- Invalid numeric strings: Passed
- Empty strings: Passed
- Missing values: Passed
- Negative amounts: Passed
- NaN: Passed
- Positive infinity: Passed
- Negative infinity: Passed
- Valid underwriting thresholds: Passed
- Zero-dollar underwriting thresholds: Passed
- Negative underwriting thresholds: Passed
- Invalid underwriting thresholds: Passed
- Invalid approved transaction amount: Passed
- Invalid declined transaction amount: Passed
- Invalid approved average transaction threshold: Passed
- Invalid approved monthly volume threshold: Passed
- Invalid suspended merchant threshold: Passed
- Regression testing: Passed
**Total Manual Test Scenarios:** 19

**Total Passed:** 19

**Success Rate:** 100%

### Automated Monetary Validation Testing Results

Automated unit testing was completed using pytest.

| Function | Scenarios | Passed | Failed |
| --- | ---: | ---: | ---: |
| validate_amount() | 9 | 9 | 0 |
| validate_threshold() | 4 | 4 | 0 |
| **Total** | **13** | **13** | **0** |

All automated monetary validation scenarios passed.

Detailed automated testing results are documented in
`TEST_PLAN.md`.

### Monetary Validation Design Limitations

Version 1.0 uses floating-point numbers for simplicity.
Future versions should use Decimal or integer cents
for greater financial precision.

Validation is retained within individual risk monitoring
functions to support independent execution and testing.
This introduces some redundant validation.

Invalid financial data associated with inactive merchants
will also prevent report generation.

### Date Validation

The application validates all transaction timestamps and chargeback dates before beginning risk monitoring.

The following date formats are supported:

- Transaction timestamps: `YYYY-MM-DD HH:MM:SS`
- Chargeback dates: `YYYY-MM-DD`

Date validation is performed using Python's `datetime.strptime()` method.

The application validates against the following conditions:

- Invalid calendar dates.
- Invalid months.
- Invalid time values.
- Incorrect date formats.
- Invalid date strings.
- Empty date values.
- Missing date values.

If an invalid date is detected, the application terminates gracefully and displays an error message containing the invalid value and expected date format.

All loaded transaction and chargeback records are validated regardless of merchant account status or transaction authorization status.

### Manual Date Validation Testing Results

Nine independent function tests were performed:

- Valid transaction timestamp: Passed.
- Valid chargeback date: Passed.
- Invalid calendar date: Passed.
- Invalid month: Passed.
- Invalid time: Passed.
- Incorrect date format: Passed.
- Invalid date string: Passed.
- Empty date string: Passed.
- Missing date value (`None`): Passed.

Five application integration tests were performed:

- Valid CSV data and initial regression test: Passed.
- Invalid transaction timestamp: Passed.
- Invalid chargeback date: Passed.
- Invalid transaction timestamp belonging to a suspended merchant: Passed.
- Restored CSV data and final regression test: Passed.

**Total Tests Performed:** 14

**Total Tests Passed:** 14

**Success Rate:** 100%

All original CSV values were restored following testing. The final regression test confirmed that the application continued to generate the expected merchant review queue.

### Automated Date Validation Testing Results

The test_validate_date() function was implemented using
pytest to independently verify date validation behavior.

- Automated test scenarios: 9
- Scenarios passed: 9
- Scenarios failed: 0
- Success rate: 100%

All nine automated date validation scenarios passed.

Detailed automated testing results are documented in
`TEST_PLAN.md`.

### Date Validation Design Limitations

- Python's `datetime.strptime()` method accepts certain formatting variations, including single-digit months and days. Strict character-level format enforcement is outside the scope of Version 1.0.
- Date values are parsed during upfront validation and again during risk monitoring. This introduces redundant processing but allows risk monitoring functions to operate independently.
- Invalid date values belonging to inactive or suspended merchants prevent the entire application from generating a report.
- Transaction timestamps are converted into date objects because Version 1.0 risk monitoring rules operate on calendar days rather than individual hours or minutes.
- Future dates are considered valid date values but are excluded from risk calculations when they fall outside the applicable evaluation window.

These limitations are acceptable for Version 1.0 and may be addressed in future versions as the application expands.

### Evaluation Date Error Handling

The get_evaluation_date() function validates user-entered
evaluation dates before CSV retrieval and risk monitoring.

Unlike invalid source data, invalid evaluation date input
does not terminate the application.

The function catches ValueError exceptions, displays an
appropriate error message, and prompts the user to enter
a valid date.

Blank input defaults to the current system date.

This approach allows users to correct invalid input
without restarting the application.

All five documented manual evaluation date testing
scenarios passed.

### Required Column Validation

Each CSV file has a defined list of required column headers. These lists are passed into the reusable retrieve() function as arguments.

The application uses set difference to compare required columns against the actual CSV headers. Short-circuit evaluation handles completely empty files by substituting an empty list when no headers exist.

If required columns are missing, the application terminates and displays the affected filename and missing column names in alphabetical order.

### Manual Testing Results

Missing CSV file: Passed

Normal operation following file restoration: Passed

Valid CSV headers: Passed

Single missing required column: Passed

Multiple missing required columns: Passed

Completely empty CSV file: Passed

### Current Limitations

Version 1.0 implements required column validation,
monetary validation, and date validation.

However, comprehensive data integrity validation
remains outside the current implementation scope.

Known limitations include:

- Duplicate CSV column headers are not detected.
- Malformed CSV record structures are not comprehensively
  validated.
- Duplicate merchant, transaction, and chargeback
  identifiers are not independently validated.
- Referential integrity between datasets is not enforced.
- Account status and authorization status values are
  not validated against predefined acceptable values.
- Non-monetary and non-date fields are not comprehensively
  validated.
- File access errors other than FileNotFoundError are
  not explicitly handled.

Future versions may incorporate additional validation
rules, database constraints, and more detailed error
reporting to improve data integrity and reliability.

Additional testing and implementation limitations
are documented in `TEST_PLAN.md`.

## 8. Design Decisions

### 8.1 Programming Language Selection

Python was selected as the primary programming language
because of its readability, built-in data processing
capabilities, and support for modular application
development.

Python also provides opportunities for future integration
with databases, data analytics, machine learning, and
artificial intelligence.

### 8.2 CSV-Based Data Storage

CSV files were selected as the initial data source because
they provide a simple, readable, and accessible format
for storing synthetic merchant, transaction, and
chargeback records.

This approach allows Version 1.0 to focus on risk
monitoring logic without introducing the additional
complexity of database implementation.

A relational database is planned for a future version
to support persistent storage, historical tracking,
and more comprehensive data integrity controls.

### 8.3 Synthetic Data

All merchant, transaction, and chargeback records used
by the application are synthetic.

No confidential merchant information, actual customer
payment information, or proprietary employer data is
used.

This approach allows realistic payments risk scenarios
to be developed and tested without exposing sensitive
financial or personal information.

### 8.4 Command-Line Interface

A command-line interface was selected to prioritize
the development and testing of core application logic
before introducing graphical user interface components.

This approach reduces implementation complexity and
allows risk monitoring functionality to be evaluated
independently of presentation-layer development.

A graphical interface and management dashboard may
be introduced in future versions.

### 8.5 Modular Function Design

Application responsibilities are separated into
individual reusable functions.

Data retrieval, validation, merchant filtering,
record grouping, risk monitoring, classification,
prioritization, and reporting are handled through
distinct functions.

This design supports:

- Separation of concerns.
- Code reusability.
- Independent function testing.
- Simplified troubleshooting.
- Improved maintainability.
- Future application expansion.

The main() function coordinates these individual
components and controls the overall application workflow.

### 8.6 Risk Monitoring Rule Selection

Version 1.0 implements three core risk monitoring rules:

- Large transaction monitoring.
- Monthly processing volume monitoring.
- Chargeback ratio monitoring.

These rules were selected because they represent
common merchant processing risk scenarios and provide
a foundation for demonstrating risk identification,
financial calculations, date-based monitoring,
and risk classification.

The monitoring thresholds represent project-defined
business requirements and are not intended to represent
universal payment industry standards.

Additional monitoring rules are reserved for future
versions to maintain a manageable initial project scope.

### 8.7 Approved Transaction Filtering

Only approved transactions are included in financial
risk monitoring calculations.

Declined transactions do not contribute to actual
approved processing volume and are therefore excluded
from large transaction monitoring, monthly processing
volume calculations, and chargeback ratio denominators.

Declined transaction records remain available in the
synthetic dataset to support future monitoring rules,
including attempted fraud and card testing detection.

### 8.8 Distinct Risk Indicator Classification

Individual risk monitoring functions return Boolean
values indicating whether their respective monitoring
conditions have been met.

Risk classification is based on distinct qualifying
risk indicators rather than the number of individual
occurrences of the same indicator.

This prevents repeated occurrences of a single
monitoring rule from artificially increasing the
assigned risk severity.

Risk classification is based on the indicators identified
during the current evaluation. Persistent historical
risk indicator correlation is reserved for future
development.

### 8.9 Consolidated Merchant Reviews

Version 1.0 generates one consolidated review per
qualifying merchant during each application execution.

All distinct qualifying risk indicators are included
within the same review.

This approach simplifies the initial review queue
and reduces duplicate investigative work.

Future versions may support separate event-based
reviews, persistent review histories, analyst ownership,
and review lifecycle management.

### 8.10 Risk-Based Queue Prioritization

Reviews are prioritized according to assigned risk
severity rather than the order in which merchants
appear in the source datasets.

High-risk reviews receive priority over medium-risk
reviews, followed by low-risk reviews.

Within each severity level, reviews are prioritized
by creation timestamp, oldest first.

This design supports the business objective of
providing greater visibility into higher-risk
merchant activity.

Dynamic prioritization based on service level
agreements and other operational requirements is
reserved for future versions.

### 8.11 In-Memory Review Storage

Generated reviews are maintained in memory using
a list of dictionaries.

Reviews are recreated each time the application
executes and are not persistently stored.

This approach simplifies initial development and
allows the application to focus on risk monitoring,
classification, and prioritization.

Persistent review storage, historical tracking,
and audit trails will require additional data
storage capabilities in future versions.

### 8.12 Configurable Evaluation Date

The application allows users to select an evaluation
date or default to the current system date.

This design supports:

- Historical processing activity evaluation.
- Repeatable testing scenarios.
- Date boundary testing.
- Consistent demonstration of synthetic risk scenarios.

Monitoring functions receive the evaluation date
as an argument rather than independently determining
the current date.

This improves testability and allows monitoring
functions to operate independently.

### 8.13 Fail-Fast Data Validation

The application validates required CSV columns,
monetary values, underwriting thresholds, transaction
timestamps, and chargeback dates before risk monitoring.

Invalid source data causes the application to terminate
with an appropriate error message.

This approach reduces the likelihood of generating
misleading risk assessments from data that fails
the implemented validation checks.

Invalid user-entered evaluation dates are treated
as recoverable errors and allow the user to retry
without restarting the application.

### 8.14 Financial Precision

Version 1.0 uses Python floating-point numbers
for monetary calculations.

This approach simplifies initial implementation
and supports the synthetic financial scenarios
included in the project.

Floating-point arithmetic can introduce precision
limitations when representing decimal monetary values.

Future versions should evaluate the use of Python's
Decimal class or integer-based monetary representations
to improve financial calculation accuracy.

### 8.15 Testing Strategy

The application uses a combination of manual testing
and automated unit testing with pytest.

Fixed evaluation dates and synthetic datasets support
repeatable testing without relying on changing
external information.

Testing includes:

- Functional testing.
- Boundary value testing.
- Negative testing.
- Integration testing.
- Regression testing.
- Boolean combination testing.

Eight automated test functions were implemented,
covering 67 documented test scenarios.

All 67 automated scenarios passed.

Detailed testing methodology, results, requirements
traceability, and known testing limitations are
documented in TEST_PLAN.md.

### 8.16 Incremental Development and Future Expansion

The application is intentionally limited in scope
for Version 1.0.

The initial development phase establishes the core
risk monitoring functionality before introducing
additional technical and operational complexity.

Future development may incorporate:

- Relational database integration.
- Additional risk monitoring rules.
- Historical risk indicator correlation.
- Persistent review management.
- Analyst assignment and workload management.
- Service level agreement monitoring.
- Management dashboards.
- Artificial intelligence and machine learning.
- Authentication and authorization.
- Security controls and audit logging.

Future enhancements will be documented and
prioritized in ROADMAP.md.

Version 1.0 serves as an educational application
and portfolio project rather than a production-ready
financial risk management system.
