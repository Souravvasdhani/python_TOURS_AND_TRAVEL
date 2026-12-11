# PRIYANSHI TOURS AND TRAVEL
**Your Journey, Our Responsibility**

Class 12 CBSE – Informatics Practices Project

---

## 1. Introduction
Priyanshi Tours and Travel is a Python-based Travel Management System built with **Pandas**, **CSV files** and **Matplotlib**. It lets users explore tourist destinations, view travel packages, compare transportation options and book a package.

The system stores travel data in a CSV file and uses Pandas to read, display, organise and analyse it. It is a simulated travel agency created for educational purposes, following the Class 12 CBSE Informatics Practices syllabus.

## 2. Objectives
- Provide information about different tourist destinations.
- Display available travel packages with prices.
- Provide different transportation options.
- Calculate the estimated expenses of trips.
- Compare travel packages based on cost.
- Maintain customer booking records.
- Perform data analysis using Pandas.
- Represent travel information through graphs.

## 3. Technologies Used
| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data handling and analysis |
| CSV | Storing travel and booking information |
| Matplotlib | Creating graphs |

## 4. Project Structure
```text
PRIYANSHI_TOURS_AND_TRAVEL/
├── main.py
├── priyanshi_tours_travel_packages.csv
├── bookings.csv
├── README.md
└── Graphs/
    ├── destination_cost.png
    ├── package_comparison.png
    └── travel_analysis.png
```

## 5. How to Run
1. Install the libraries (once): `pip install pandas matplotlib`
2. Open a terminal **inside the project folder**.
3. Run: `python main.py`

> Run the program from inside the project folder so it can find the CSV files and the `Graphs` folder.

## 6. Main Menu
```text
PRIYANSHI TOURS AND TRAVEL
YOUR JOURNEY, OUR RESPONSIBILITY

MAIN MENU
1. Destinations
2. Travel Packages
3. Transportation Facilities
4. Booking System
5. Package Analysis
6. Exit
```

### Option 1 – Destinations
Shows the 10 destinations; the user can pick one to see its package details.

| Destination | State |
|---|---|
| Jaipur | Rajasthan |
| Udaipur | Rajasthan |
| Delhi | Delhi |
| Shimla | Himachal Pradesh |
| Manali | Himachal Pradesh |
| Varanasi | Uttar Pradesh |
| Goa | Goa |
| Mumbai | Maharashtra |
| Rishikesh | Uttarakhand |
| Amritsar | Punjab |

### Option 2 – Travel Packages
Lists all packages sorted by price (starting price by Bus). Choosing a destination shows the full breakup: hotel, food, sightseeing, other expenses, estimated total and final price for every transport mode.

| Package | Duration | Price per person (by Bus) |
|---|---|---|
| Jaipur Tour | 3 Days | ₹8,050 |
| Manali Tour | 5 Days | ₹21,678 |
| Goa Tour | 4 Days | ₹21,160 |

**Pricing rules**
- Hotel cost = hotel cost per night × (days − 1)
- Food cost = food cost per day × days
- Estimated total = transport + hotel + food + sightseeing + other expenses
- **Final package price = estimated total + 15% service charge**

### Option 3 – Transportation Facilities
Compare Flight, Train, Bus and Car costs for one destination, or view a pivot table of transport costs for all destinations. Unavailable modes are marked "Not Available".

### Option 4 – Booking System
1. Enter name
2. Select destination
3. Package is shown
4. Select transport (only available modes are listed)
5. Enter number of travellers
6. View the total amount and confirm
7. The booking is saved to `bookings.csv` with an auto-generated ID (B001, B002, …)

The booking total changes with the transport chosen, because transport cost is part of the package price. There is also a "view all bookings" option showing the total revenue.

### Option 5 – Package Analysis
**Text analysis:** cheapest and most expensive package, average/min/max price, transport cost comparison, hotel vs food expenses, most economical destination, and `describe()`.

**Graphs** (saved in `Graphs/`):
| Graph | Shows | File |
|---|---|---|
| Bar graph | Package price by destination and transport | `package_comparison.png` |
| Line graph | Expense heads across destinations | `destination_cost.png` |
| Histogram | Distribution of package prices | `travel_analysis.png` |

No pie chart and no `os` module are used.

## 7. CSV Database
`priyanshi_tours_travel_packages.csv` holds 40 records (10 destinations × 4 transport modes).

Columns: `Package_ID`, `Destination_ID`, `Destination`, `State`, `Package_Name`, `Duration_Days`, `Transport_Mode`, `Transport_Cost_Per_Person_INR`, `Hotel_Cost_Per_Night_INR`, `Food_Cost_Per_Day_INR`, `Sightseeing_Cost_Per_Person_INR`, `Other_Expenses_Per_Person_INR`, `Estimated_Total_Cost_Per_Person_INR`, `Package_Price_Per_Person_INR`, `Availability`

`bookings.csv` columns: `Booking_ID`, `Booking_Date`, `Customer_Name`, `Destination`, `Package_Name`, `Transport_Mode`, `Travellers`, `Price_Per_Person_INR`, `Total_Amount_INR`

## 8. CBSE IP Concepts Demonstrated
| Class 12 IP concept | Project application |
|---|---|
| Series | Individual travel data (e.g. one price column, `describe()` output) |
| DataFrame | Complete package and booking records |
| CSV Reading | `read_csv()` |
| CSV Writing | `to_csv()` |
| Data Selection | Selecting destinations and columns, `loc`, `iloc` |
| Data Analysis | `mean()`, `min()`, `max()`, `describe()`, `groupby()` |
| Sorting | `sort_values()` on package prices |
| Filtering | Finding available packages, filtering by destination |
| Matplotlib | Bar, line and histogram graphs |

## 9. Expected Outcome
A complete, menu-driven travel management system in which users can explore destinations, compare packages, select transportation, make bookings that are saved to a file, and analyse travel expenses with Pandas and Matplotlib.

---
*This is a simulated system for educational purposes. No real bookings or payments are made.*