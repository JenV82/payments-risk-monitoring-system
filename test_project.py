import pytest
from datetime import date, datetime
from project import validate_amount, validate_threshold, validate_date, check_large_transaction, check_monthly_volume, check_chargeback_ratio, classify_risk, sort_reviews


def test_validate_amount():
    assert validate_amount("500.00") == 500.0
    assert validate_amount("0.00") == 0.0
    with pytest.raises(SystemExit):
        validate_amount("abc")
    with pytest.raises(SystemExit):
        validate_amount("")
    with pytest.raises(SystemExit):
        validate_amount(None)
    with pytest.raises(SystemExit):
        validate_amount("-500.00")
    with pytest.raises(SystemExit):
        validate_amount("nan")
    with pytest.raises(SystemExit):
        validate_amount("inf")
    with pytest.raises(SystemExit):
        validate_amount("-inf")


def test_validate_threshold():
    assert validate_threshold("200.00") == 200.0
    with pytest.raises(SystemExit):
        validate_threshold("0.00")
    with pytest.raises(SystemExit):
        validate_threshold("-200.00")
    with pytest.raises(SystemExit):
        validate_threshold("abc")


def test_validate_date():
    assert validate_date("2026-12-08 08:00:00", "%Y-%m-%d %H:%M:%S") == date(2026, 12, 8)
    assert validate_date("2026-12-08", "%Y-%m-%d") == date(2026, 12, 8)
    with pytest.raises(SystemExit):
        validate_date("2026-02-30", "%Y-%m-%d")
    with pytest.raises(SystemExit):
        validate_date("2026-13-01", "%Y-%m-%d")
    with pytest.raises(SystemExit):
        validate_date("2026-12-08 25:00:00", "%Y-%m-%d %H:%M:%S")
    with pytest.raises(SystemExit):
        validate_date("12/08/2026", "%Y-%m-%d")
    with pytest.raises(SystemExit):
        validate_date("hello", "%Y-%m-%d")
    with pytest.raises(SystemExit):
        validate_date("", "%Y-%m-%d")
    with pytest.raises(SystemExit):
        validate_date(None, "%Y-%m-%d")


def test_check_large_transaction():
    merchant = {"approved_avg_transaction": "200.00"}
    evaluation_date = date(2026, 12, 8)
    transaction = {"transaction_datetime": "2026-12-08 08:00:00",
                   "authorization_status": "Approved", "amount": "599.99"}

    assert check_large_transaction(merchant, [transaction], evaluation_date) is False

    transaction["amount"] = "600.00"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is True

    transaction["amount"] = "600.01"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is True

    transaction["authorization_status"] = "Declined"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is False

    transaction["authorization_status"] = "Approved"
    transaction["transaction_datetime"] = "2026-11-09 08:00:00"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is True

    transaction["transaction_datetime"] = "2026-11-08 08:00:00"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is False

    transaction["transaction_datetime"] = "2026-12-09 08:00:00"

    assert check_large_transaction(merchant, [transaction], evaluation_date) is False
    assert check_large_transaction(merchant, [], evaluation_date) is False


def test_check_monthly_volume():
    merchant = {"approved_monthly_volume": "100000.00"}
    evaluation_date = date(2026, 12, 8)
    transaction = {"transaction_datetime": "2026-12-08 08:00:00",
                   "authorization_status": "Approved", "amount": "299999.99"}

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is False

    transaction["amount"] = "300000.00"

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is True

    transaction["amount"] = "300000.01"

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is True

    transaction["amount"] = "150000.00"
    transaction2 = {"transaction_datetime": "2026-12-07 09:00:00",
                   "authorization_status": "Approved", "amount": "150000.00"}

    assert check_monthly_volume(merchant, [transaction, transaction2], evaluation_date) is True

    transaction2["authorization_status"] = "Declined"

    assert check_monthly_volume(merchant, [transaction, transaction2], evaluation_date) is False

    transaction["amount"] = "300000.00"
    transaction["transaction_datetime"] = "2026-12-01 08:00:00"

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is True

    transaction["transaction_datetime"] = "2026-11-30 08:00:00"

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is False

    transaction["transaction_datetime"] = "2026-12-09 08:00:00"

    assert check_monthly_volume(merchant, [transaction], evaluation_date) is False


def test_check_chargeback_ratio():
    evaluation_date = date(2026, 12, 8)
    transaction = {"transaction_datetime": "2026-12-08 08:00:00",
                   "authorization_status": "Approved", "amount": "50000.00"}
    chargeback = {"received_date": "2026-12-08", "amount": "499.00"}

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False

    transaction["amount"] = "50000.00"
    chargeback["amount"] = "500.00"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is True

    transaction["amount"] = "100000.00"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False

    transaction["amount"] = "10000.00"
    chargeback["amount"] = "400.00"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False

    transaction["amount"] = "50000.00"
    chargeback["amount"] = "600.00"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is True

    transaction["amount"] = "25000.00"
    transaction2 = {"transaction_datetime": "2026-12-07 09:00:00",
                    "authorization_status": "Approved", "amount": "25000.00"}
    chargeback["amount"] = "250.00"
    chargeback2 = {"received_date": "2026-12-07", "amount": "250.00"}

    assert check_chargeback_ratio([transaction, transaction2], [chargeback, chargeback2], evaluation_date) is True

    transaction2["amount"] = "50000.00"

    assert check_chargeback_ratio([transaction, transaction2], [chargeback, chargeback2], evaluation_date) is False

    transaction2["authorization_status"] = "Declined"

    assert check_chargeback_ratio([transaction, transaction2], [chargeback, chargeback2], evaluation_date) is True

    transaction["amount"] = "50000.00"
    chargeback["amount"] = "500.00"
    chargeback["received_date"] = "2026-11-09"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is True

    chargeback["received_date"] = "2026-11-08"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False

    chargeback["received_date"] = "2026-12-09"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False

    transaction2["authorization_status"] = "Approved"
    transaction2["transaction_datetime"] = "2026-11-09 09:00:00"
    chargeback["received_date"] = "2026-12-08"

    assert check_chargeback_ratio([transaction, transaction2], [chargeback], evaluation_date) is False

    transaction2["transaction_datetime"] = "2026-11-08 09:00:00"

    assert check_chargeback_ratio([transaction, transaction2], [chargeback], evaluation_date) is True

    transaction2["transaction_datetime"] = "2026-12-09 09:00:00"

    assert check_chargeback_ratio([transaction, transaction2], [chargeback], evaluation_date) is True
    assert check_chargeback_ratio([transaction], [], evaluation_date) is False
    assert check_chargeback_ratio([], [chargeback], evaluation_date) is False
    assert check_chargeback_ratio([], [], evaluation_date) is False

    transaction["amount"] = "0.00"

    assert check_chargeback_ratio([transaction], [chargeback], evaluation_date) is False


def test_classify_risk():
    assert classify_risk(False, False, False) is None
    assert classify_risk(True, False, False) == "Low"
    assert classify_risk(False, True, False) == "Low"
    assert classify_risk(False, False, True) == "Medium"
    assert classify_risk(True, True, False) == "Medium"
    assert classify_risk(True, False, True) == "High"
    assert classify_risk(False, True, True) == "High"
    assert classify_risk(True, True, True) == "High"


def test_sort_reviews():
    review1 = {"merchant_id": "1001", "risk_level": "Low",
               "created_at": datetime(2026, 12, 8, 8, 0, 0)}
    review2 = {"merchant_id": "1002", "risk_level": "High",
                   "created_at": datetime(2026, 12, 8, 9, 0, 0)}
    review3 = {"merchant_id": "1003", "risk_level": "Medium",
                   "created_at": datetime(2026, 12, 8, 7, 0, 0)}
    review4 = {"merchant_id": "1004", "risk_level": "High",
                   "created_at": datetime(2026, 12, 8, 8, 0, 0)}
    review5 = {"merchant_id": "1005", "risk_level": "Low",
                   "created_at": datetime(2026, 12, 8, 7, 0, 0)}
    review_queue = [review1, review2, review3, review4, review5]

    assert sort_reviews(review_queue) == [review4, review2, review3, review5, review1]

    review_queue = []

    assert sort_reviews(review_queue) == []
