import csv
import math
import sys
from datetime import date, datetime, timedelta


def main():
    evaluation_date = get_evaluation_date()
    merchant_columns = ["merchant_id", "legal_name", "dba", "mcc", "business_type",
                        "underwriting_risk", "approved_avg_transaction",
                        "approved_monthly_volume", "account_status"]
    transaction_columns = ["transaction_id", "merchant_id", "transaction_datetime",
                           "customer_id", "amount", "authorization_status",
                           "cvv2_result", "avs_result"]
    chargeback_columns = ["chargeback_id", "transaction_id", "merchant_id",
                          "received_date", "amount", "reason_code"]
    merchants = retrieve("merchants.csv", merchant_columns)
    transactions = retrieve("transactions.csv", transaction_columns)
    chargebacks = retrieve("chargebacks.csv", chargeback_columns)
    validate_monetary_data(merchants, transactions, chargebacks)
    validate_date_data(transactions, chargebacks)
    active_merchants = filter_active(merchants)
    grouped_transactions = group_by_merchant(transactions)
    grouped_chargebacks = group_by_merchant(chargebacks)

    review_queue = []

    for merchant in active_merchants:
        merchant_id = merchant["merchant_id"]
        merchant_transactions = grouped_transactions.get(merchant_id, [])
        merchant_chargebacks = grouped_chargebacks.get(merchant_id, [])
        large_transaction_flag = check_large_transaction(merchant, merchant_transactions, evaluation_date)
        monthly_volume_flag = check_monthly_volume(merchant, merchant_transactions, evaluation_date)
        chargeback_ratio_flag = check_chargeback_ratio(merchant_transactions, merchant_chargebacks, evaluation_date)
        risk_level = classify_risk(large_transaction_flag, monthly_volume_flag, chargeback_ratio_flag)
        if risk_level is not None:
            flags = []
            if large_transaction_flag:
                flags.append("Large Transaction")
            if monthly_volume_flag:
                flags.append("Monthly Volume")
            if chargeback_ratio_flag:
                flags.append("Chargeback Ratio")
            review = {"merchant_id":merchant_id, "business_name":merchant["dba"],
                    "risk_level":risk_level, "flags":flags, "created_at":datetime.now()}
            review_queue.append(review)

    sorted_queue = sort_reviews(review_queue)

    display_reviews(sorted_queue)


def retrieve(filename, required_columns):
    try:
        with open(filename, "r") as infile:
            reader = csv.DictReader(infile)
            missing_columns = set(required_columns) - set(reader.fieldnames or [])
            if missing_columns:
                formatted_columns = ", ".join(sorted(missing_columns))
                sys.exit(f"Error: {filename} is missing required columns: {formatted_columns}")
            records = []
            for row in reader:
                records.append(row)

        return records

    except FileNotFoundError:
        sys.exit(f"Error: {filename} could not be found.")

def validate_amount(value):
    try:
        amount = float(value)
    except (ValueError, TypeError):
        sys.exit(f"Error: Invalid monetary amount: {value}")

    if not math.isfinite(amount):
        sys.exit(f"Error: Monetary amount must be finite: {value}")

    if amount < 0:
        sys.exit(f"Error: Monetary amount cannot be negative: {value}")

    return amount


def validate_threshold(value):
    amount = validate_amount(value)
    if amount == 0:
        sys.exit(f"Error: Underwriting threshold must be greater than zero: {value}")

    return amount


def validate_monetary_data(merchants, transactions, chargebacks):
    for merchant in merchants:
        validate_threshold(merchant["approved_avg_transaction"])
        validate_threshold(merchant["approved_monthly_volume"])
    for transaction in transactions:
        validate_amount(transaction["amount"])
    for chargeback in chargebacks:
        validate_amount(chargeback["amount"])


def validate_date(value, date_format):
    try:
        return datetime.strptime(value, date_format).date()
    except (ValueError, TypeError):
        sys.exit(f"Error: Invalid date: {value}. Expected format: {date_format}")


def validate_date_data(transactions, chargebacks):
    for transaction in transactions:
        validate_date(transaction["transaction_datetime"], "%Y-%m-%d %H:%M:%S")

    for chargeback in chargebacks:
        validate_date(chargeback["received_date"], "%Y-%m-%d")


def filter_active(merchants):
    active_merchants = []

    for merchant in merchants:
        if merchant["account_status"] == "Active":
            active_merchants.append(merchant)

    return active_merchants


def group_by_merchant(records):
    grouped = {}

    for record in records:
        merchant_id = record["merchant_id"]
        grouped.setdefault(merchant_id, []).append(record)

    return grouped


def check_large_transaction(merchant, transactions, evaluation_date):
    threshold = validate_threshold(merchant["approved_avg_transaction"]) * 3
    start_date = evaluation_date - timedelta(days=29)

    for transaction in transactions:
        transaction_date = validate_date(transaction["transaction_datetime"], "%Y-%m-%d %H:%M:%S")
        if transaction["authorization_status"] == "Approved" and start_date <= transaction_date <= evaluation_date and validate_amount(transaction["amount"]) >= threshold:
            return True

    return False


def check_monthly_volume(merchant, transactions, evaluation_date):
    threshold = validate_threshold(merchant["approved_monthly_volume"]) * 3
    total_volume = 0
    start_date = evaluation_date.replace(day=1)

    for transaction in transactions:
        transaction_date = validate_date(transaction["transaction_datetime"], "%Y-%m-%d %H:%M:%S")
        if transaction["authorization_status"] == "Approved" and start_date <= transaction_date <= evaluation_date:
            transaction_amount = validate_amount(transaction["amount"])
            total_volume += transaction_amount

    return total_volume >= threshold


def check_chargeback_ratio(transactions, chargebacks, evaluation_date):
    total_volume = 0
    total_chargebacks = 0
    start_date = evaluation_date - timedelta(days=29)

    for transaction in transactions:
        transaction_date = validate_date(transaction["transaction_datetime"], "%Y-%m-%d %H:%M:%S")
        if transaction["authorization_status"] == "Approved" and start_date <= transaction_date <= evaluation_date:
            transaction_amount = validate_amount(transaction["amount"])
            total_volume += transaction_amount

    for chargeback in chargebacks:
        chargeback_date = validate_date(chargeback["received_date"], "%Y-%m-%d")
        if start_date <= chargeback_date <= evaluation_date:
            chargeback_amount = validate_amount(chargeback["amount"])
            total_chargebacks += chargeback_amount

    if total_volume == 0:
        return False

    return (total_chargebacks / total_volume) * 100 >= 1 and total_chargebacks >= 500


def classify_risk(large_transaction_flag, monthly_volume_flag, chargeback_ratio_flag):
    if chargeback_ratio_flag and (large_transaction_flag or monthly_volume_flag):
        return "High"
    elif chargeback_ratio_flag or (large_transaction_flag and monthly_volume_flag):
        return "Medium"
    elif large_transaction_flag or monthly_volume_flag:
        return "Low"
    else:
        return None


def sort_reviews(review_queue):
    risk_priority = {"High":1, "Medium":2, "Low":3}
    return sorted(review_queue, key=lambda review: (risk_priority[review["risk_level"]], review["created_at"]))


def display_reviews(review_queue):
    print("=" * 50)
    print("PAYMENTS RISK MONITORING SYSTEM")
    print("=" * 50)
    print(f"Total Reviews: {len(review_queue)}")
    if not review_queue:
        print("No merchant reviews required.")
        print("=" * 50)
        return
    for review in review_queue:
        print("-" * 50)
        print(f"Merchant ID: {review['merchant_id']}")
        print(f"Business Name: {review['business_name']}")
        print(f"Risk Level: {review['risk_level']}")
        formatted_flags = ", ".join(review["flags"])
        print(f"Risk Flags: {formatted_flags}")
        formatted_timestamp = review["created_at"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"Created at: {formatted_timestamp}")
    print("=" * 50)


def get_evaluation_date():
    while True:
        user_date = input("Enter evaluation date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not user_date:
            return date.today()
        try:
            return datetime.strptime(user_date, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date. Please enter a valid date in YYYY-MM-DD format.")


if __name__ == "__main__":
    main()
