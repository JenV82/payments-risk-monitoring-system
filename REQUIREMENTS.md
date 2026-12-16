# Payments Risk Monitoring System

## 1. Project Overview

The Payments Risk Monitoring System is designed to help payments risk analysts identify, classify and prioritize merchant risk reviews based on high, medium and low risk levels. The system aims to improve operational efficiency by ensuring higher-risk activity receives appropriate attention. Future enhancements will incorporate service-level agreement (SLA) tracking to support timely investigations.

## 2. Business Problem

Higher-risk merchant reviews can become obscured by the volume of low- and medium-risk reviews within a risk monitoring queue. These higher-risk reviews require immediate prioritization and typically involve more extensive investigation and analysis. Without effective risk classification and prioritization, analysts may spend valuable time reviewing lower-risk activity while potentially significant financial and fraud risks remain unaddressed.

## 3. Project Objectives

The primary objective of the Payments Risk Monitoring System is to improve the visibility and prioritization of higher-risk merchant activity.

The system aims to:

- Identify and classify merchant risk activity into high, medium and low risk levels.

- Position higher-risk reviews at the top of the review queue.

- Enable analysts to identify reviews requiring immediate investigation.

- Prioritize medium-risk reviews ahead of low-risk reviews.

- Improve operational efficiency through consistent risk classification and prioritization.

## 4. Target Users

The Payments Risk Monitoring System is intended for payments risk management teams within the financial technology (fintech) and payment processing industries.

**Risk Analysts:** Utilize the system to identify and prioritize merchant risk activity, ensuring higher-risk reviews receive timely investigation and analysis.

**Risk Managers:** Utilize the system to gain visibility into the distribution of risk levels within the review queue and support operational oversight.

## 5. Functional Requirements

### FR-001 - Merchant Account Information

The system must be able to access simulated merchant account
information, including:

- Merchant identification number (MID)
- Legal business name
- Doing business as (DBA) name
- Merchant category code (MCC)
- Business type
- Underwriting risk level
- Approved average transaction amount
- Approved monthly processing volume

### FR-002 - Transaction Information

The system must be able to access simulated transaction
information, including:

- Unique transaction identification number
- Merchant identification number (MID)
- Merchant account status
- Transaction date and time
- Simulated customer identification number
- Transaction amount
- Transaction authorization status
- CVV2 verification result
- Address Verification Service (AVS) result

Version 1.0 will monitor active merchant accounts only.
Monitoring of suspended and terminated accounts will
be introduced in future versions.

### FR-003 - Chargeback Information

The system must be able to access simulated chargeback
information, including:

- Unique chargeback identification number
- Original transaction identification number
- Merchant identification number (MID)
- Chargeback received date
- Chargeback amount
- Chargeback reason code

The system must be able to access historical chargeback
activity for each merchant within a rolling 30-day period,
including:

- Total number of chargebacks
- Total dollar amount of chargebacks
- Total processing dollar volume
- Dollar-based chargeback ratio

### FR-004 - Risk Monitoring

The system must evaluate merchant processing activity
and identify the following risk indicators:

- Large Transaction: A transaction reaching or exceeding
  three times the approved average transaction amount.

- Excessive Monthly Volume: Calendar-month processing
  volume reaching or exceeding three times the approved
  monthly processing volume.

- Elevated Chargeback Ratio: A rolling 30-day dollar-based
  chargeback ratio of at least 1%, with a minimum total
  chargeback amount of $500.

- Only approved transactions will be included in
  large transaction and monthly processing volume
  monitoring calculations.

- Only approved transactions will be included in
  large transaction monitoring, monthly processing
  volume calculations, and rolling 30-day processing
  volume calculations for chargeback ratios.

  ### FR-005 - Risk Classification

The system must classify identified merchant risk activity
according to the following criteria:

- No risk indicators: No review generated.
- One low-risk indicator: Low risk.
- Two distinct low-risk indicators: Medium risk.
- One medium-risk indicator: Medium risk.
- One medium-risk indicator combined with at least one
  low-risk indicator: High risk.

Risk classification must consider distinct risk indicators
identified within a rolling 30-day period.

### FR-006 - Review Queue Prioritization

The system must prioritize generated risk reviews
according to the following criteria:

- High-risk reviews receive the highest priority.
- Medium-risk reviews receive the second-highest priority.
- Low-risk reviews receive the lowest priority.
- Reviews within the same risk level must be ordered
  from oldest to newest based on their creation date
  and time.

  ### FR-007 - Risk Review Reporting

The system must display a prioritized risk review queue
containing the following information for each review:

- Merchant identification number (MID)
- Business name
- Assigned risk level
- Risk indicators responsible for the review
- Date and time the review entered the queue

The report must present reviews in accordance with the
prioritization criteria established in FR-006.

## 6. Project Scope

### Version 1.0 - CS50P Final Project

The initial version will focus on core merchant risk
monitoring, classification and review prioritization.

### In Scope

- Python-based application
- Simulated merchant account data
- Simulated transaction and chargeback data
- Three core risk monitoring rules
- Risk indicator correlation
- Risk severity classification
- Prioritized risk review queue
- Terminal-based risk reporting
- Unit testing using pytest

### Out of Scope

- Live payment processing integrations
- Real merchant or customer information
- Relational database integration
- Graphical user interface
- Analyst assignment and review ownership
- SLA tracking
- Management approval workflows
- Financial intervention management
- User authentication and authorization
- Automated merchant communications

## 7. Future Enhancements

Future versions of the Payments Risk Monitoring System
may incorporate the following enhancements:

- SQL database integration
- Advanced risk monitoring rules
- Card testing detection
- MATCH monitoring
- Automated analyst assignments
- Weighted analyst workload management
- SLA tracking and escalation
- Merchant communication history
- Management approval workflows
- Settlement funds and reserve management
- Role-based access control
- Audit trails and record integrity
- Graphical user interface and reporting dashboards
- AI-assisted risk analysis and anomaly detection

These enhancements will be evaluated and prioritized
during future development phases.
