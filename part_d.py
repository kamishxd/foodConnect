# #File	Stores
# donors.csv	Donor ID, name, contact, location
# donations.json	Donation ID, donor ID, food name, quantity, type, expiry
# distributions.json	Transaction ID, NGO, donation ID, quantity distributed

import csv
import json
from datetime import datetime
import os


# =====================================
# 1. SAVE DONOR RECORDS IN CSV
# =====================================

def save_donors(donors):
    with open("donors.csv", "w", newline="") as file:
        fieldnames = ["donor_id", "name", "contact", "location"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(donors)

    print("Donor records saved successfully!")


# =====================================
# 2. STORE DONATION DETAILS IN JSON
# =====================================

def save_donations(donations):
    with open("donations.json", "w") as file:
        json.dump(donations, file, indent=4)

    print("Donation records saved successfully!")


# =====================================
# 3. STORE DISTRIBUTION TRANSACTIONS
# =====================================

def save_distributions(distributions):
    with open("distributions.json", "w") as file:
        json.dump(distributions, file, indent=4)

    print("Distribution transactions saved successfully!")


# =====================================
# 4. LOAD PREVIOUS RECORDS
# =====================================

def load_donors():
    try:
        with open("donors.csv", "r") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


def load_donations():
    try:
        with open("donations.json", "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def load_distributions():
    try:
        with open("distributions.json", "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


# =====================================
# 5. GENERATE FOOD DONATION REPORT
# =====================================

def donation_report(donations):

    print("\n========== FOOD DONATION REPORT ==========")

    total_donations = len(donations)
    total_quantity = sum(
        float(d.get("quantity", 0)) for d in donations
    )

    print("Total number of donations:", total_donations)
    print("Total food donated:", total_quantity)

    for donation in donations:
        print(
            "Donation ID:", donation.get("donation_id"),
            "| Food:", donation.get("food_name"),
            "| Quantity:", donation.get("quantity"),
            "| Type:", donation.get("food_type")
        )


# =====================================
# 6. GENERATE DISTRIBUTION REPORT
# =====================================

def distribution_report(distributions):

    print("\n========== DISTRIBUTION REPORT ==========")

    total_transactions = len(distributions)

    total_distributed = sum(
        float(d.get("quantity", 0)) for d in distributions
    )

    print("Total distribution transactions:", total_transactions)
    print("Total food distributed:", total_distributed)

    for transaction in distributions:
        print(
            "Transaction ID:", transaction.get("transaction_id"),
            "| NGO:", transaction.get("ngo_name"),
            "| Donation ID:", transaction.get("donation_id"),
            "| Quantity:", transaction.get("quantity")
        )


# =====================================
# 7. COMPLETE FOODCONNECT REPORT
# =====================================

def generate_report(donors, donations, distributions):

    donation_report(donations)
    distribution_report(distributions)

    total_donated = sum(
        float(d.get("quantity", 0)) for d in donations
    )

    total_distributed = sum(
        float(d.get("quantity", 0)) for d in distributions
    )

    if total_donated > 0:
        percentage = (total_distributed / total_donated) * 100
    else:
        percentage = 0

    print("\n========== OVERALL ANALYTICS ==========")
    print("Registered donors:", len(donors))
    print("Total food donated:", total_donated)
    print("Total food distributed:", total_distributed)
    print("Successful distribution:", round(percentage, 2), "%")


# =====================================
# 8. SAVE ALL RECORDS
# =====================================

def save_all_records(donors, donations, distributions):

    save_donors(donors)
    save_donations(donations)
    save_distributions(distributions)


# =====================================
# 9. LOAD ALL RECORDS
# =====================================

def load_all_records():

    donors = load_donors()
    donations = load_donations()
    distributions = load_distributions()

    print("Previous records loaded successfully!")

    return donors, donations, distributions




