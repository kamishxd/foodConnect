# FoodConnect – Food Donation & Distribution Management System

## Problem Statement
Restaurants, hotels, and individuals often have surplus food that can be distributed to people in need. Manual coordination frequently leads to food wastage, delayed distribution, and poor tracking of donated food.

**FoodConnect** is a Python-based console application that streamlines food donation registration, NGO request handling, distribution tracking, expiry monitoring, and food-saving analytics.

---

## Core Modules & Features

### A. Donor Management
- Register donors with Donor ID, Name, Contact Number, and Location.
- Display all registered donors.
- Search donors by ID or Name.
- Update donor details.
- Delete donor records.
- Display donor-wise donation history.

### B. Food Donation Management (`food_donation.py`)
- Add food donations with auto-incrementing Donation ID (`1` to `n`), Food Name, Quantity, Food Type, and Expiry Date (`YYYY-MM-DD`).
- Display available (non-expired, in-stock) donations.
- Search donations by Donation ID or Food Type.
- Update available food quantity.
- Identify donations nearing expiry (within 2 days).
- Prevent distribution of expired food.

### C. Distribution and Analytics
- Register NGO food requests.
- Verify food availability before distribution.
- Allocate food to eligible requests.
- Calculate total food distributed.
- Identify the top 3 donors.
- Calculate the percentage of food successfully distributed.

### D. Reports and Data Management
- Save donor records in CSV format.
- Store donation details in JSON format.
- Store distribution transactions.
- Load previous records on startup.
- Generate food donation and distribution reports.

---

## Tech Stack
- **Language:** Python 3 (Standard Library only — `datetime`, `csv`, `json`)
- **Storage:** CSV (donor records) & JSON (donations and distribution logs)

---

## Project Structure
```text
hackathon/
├── food_donation.py   # Part B: Food Donation Management
└── README.md          # Project documentation
```
*(Additional modules for Parts A, C, D and a combined `main.py` entry point can be integrated into this folder.)*

---

## Getting Started

### Prerequisites
- Python 3.8 or higher installed on your system.

### Running the Food Donation Module (Part B)
```bash
python food_donation.py
```

### Menu Options (Part B)
```text
1.Add  2.Display  3.Search  4.Update Qty  5.Nearing Expiry  6.Distribute  7.Exit
```

1. **Add** – Enter Food Name, Quantity, Food Type, and Expiry Date (`YYYY-MM-DD`). Donation ID is assigned automatically starting from `1`.
2. **Display** – Lists all currently available (non-expired, quantity > 0) donations.
3. **Search** – Look up donations by Donation ID or Food Type.
4. **Update Qty** – Modify the available quantity for a given Donation ID.
5. **Nearing Expiry** – Highlights available donations expiring within 2 days.
6. **Distribute** – Deducts distributed quantity and automatically blocks expired items.
7. **Exit** – Closes the menu.

---

## Data Format (Donations)
Each donation is stored as a dictionary (ready for JSON serialization):
```json
{
  "donation_id": 1,
  "food_name": "Veg Biryani",
  "quantity": 20,
  "food_type": "Veg",
  "expiry_date": "2026-12-24"
}
```
