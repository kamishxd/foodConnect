
import csv
import json

def save_donors(donors):
    with open("donors.csv", "w", newline="") as file:
        fieldnames = ["donor_id", "name", "contact", "location"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(donors)

    print("Donor records saved successfully!")

def save_donations(donations):
    with open("donations.json", "w") as file:
        json.dump(donations, file, indent=4)

    print("Donation records saved successfully!")

def save_distributions(distributions):
    with open("distributions.json", "w") as file:
        json.dump(distributions, file, indent=4)

    print("Distribution transactions saved successfully!")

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
            "Food:", donation.get("food_name"),
            "Quantity:", donation.get("quantity"),
            "Type:", donation.get("food_type")
        )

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
            "NGO:", transaction.get("ngo_name"),
            "Donation ID:", transaction.get("donation_id"),
            "Quantity:", transaction.get("quantity")
        )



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

    print("\n========== OVERALL REPORT ==========")
    print("Registered donors:", len(donors))
    print("Total food donated:", total_donated)
    print("Total food distributed:", total_distributed)
    print("Successful distribution:", round(percentage, 2), "%")

def save_all_records(donors, donations, distributions):
    save_donors(donors)
    save_donations(donations)
    save_distributions(distributions)

def load_all_records():
    donors = load_donors()
    donations = load_donations()
    distributions = load_distributions()
    print("Previous records loaded successfully!")
    return donors, donations, distributions



              




