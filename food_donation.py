from datetime import datetime, date
donations = []

def parseDate(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None
    
def isExpired(text):
    d = parseDate(text)
    return d is None or d < date.today()

def findById(donationId):
    return next((d for d in donations if str(d["donation_id"]) == str(donationId).strip()), None)

def show(d):
    status = "EXPIRED" if isExpired(d["expiry_date"]) else ("Empty" if d["quantity"] == 0 else "Available")
    print(f"ID:{d['donation_id']} | {d['food_name']} | Qty:{d['quantity']} | {d['food_type']} | Exp:{d['expiry_date']} | {status}")

def addDonation():
    name = input("Food Name: ").strip()
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return
    ftype = input("Food Type: ").strip()
    exp = input("Expiry Date (YYYY-MM-DD): ").strip()

    if not name or not ftype or qty <= 0 or parseDate(exp) is None:
        print("Invalid details. Donation not added.")
        return

    donationId = len(donations) + 1
    donations.append({
        "donation_id": donationId,
        "food_name": name,
        "quantity": qty,
        "food_type": ftype,
        "expiry_date": exp,
    })
    print(f"Added donation ID {donationId}.")

def displayAvailable():
    items = [d for d in donations if d["quantity"] > 0 and not isExpired(d["expiry_date"])]
    if not items:
        print("No available donations.")
    for d in items:
        show(d)

def searchDonations():
    key = input("Search by (1) ID or (2) Food Type: ").strip()
    if key == "1":
        d = findById(input("Enter Donation ID: "))
        show(d) if d else print("Donation not found.")
    elif key == "2":
        ftype = input("Enter Food Type: ").strip().lower()
        matches = [d for d in donations if d["food_type"].lower() == ftype]
        if not matches:
            print("No matching donations.")
        for d in matches:
            show(d)
    else:
        print("Invalid choice.")

def updateQuantity():
    d = findById(input("Enter Donation ID: "))
    if not d:
        print("Donation not found.")
        return
    try:
        qty = int(input(f"New quantity (current {d['quantity']}): "))
        if qty < 0:
            raise ValueError
    except ValueError:
        print("Invalid quantity.")
        return
    d["quantity"] = qty
    print("Quantity updated.")

def nearingExpiry(days=2):
    today = date.today()
    found = False
    for d in donations:
        exp = parseDate(d["expiry_date"])
        if exp and d["quantity"] > 0 and 0 <= (exp - today).days <= days:
            print(f"[{(exp - today).days}d left] ", end="")
            show(d)
            found = True
    if not found:
        print(f"No donations expiring within {days} days.")

def distributeFood():
    d = findById(input("Enter Donation ID: "))
    if not d:
        print("Donation not found.")
        return
    if isExpired(d["expiry_date"]):
        print(f"BLOCKED: '{d['food_name']}' expired on {d['expiry_date']}.")
        return
    try:
        amt = int(input(f"Quantity to distribute (available {d['quantity']}): "))
        if amt <= 0 or amt > d["quantity"]:
            raise ValueError
    except ValueError:
        print("Invalid quantity.")
        return
    d["quantity"] -= amt
    print(f"Distributed {amt}. Remaining: {d['quantity']}.")

def menu():
    actions = {
        "1": addDonation, "2": displayAvailable, "3": searchDonations,
        "4": updateQuantity, "5": nearingExpiry, "6": distributeFood,
    }
    while True:
        print("\n1.Add \n2.Display \n3.Search \n4.Update Qty \n5.Nearing Expiry \n6.Distribute \n7.Exit")
        choice = input("Choice: ").strip()
        if choice == "7":
            break
        actions.get(choice, lambda: print("Invalid choice."))()


if __name__ == "__main__":
    menu()
