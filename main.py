"""
PRIYANSHI TOURS AND TRAVEL
Your Journey, Our Responsibility

Class 12 CBSE - Informatics Practices Project
Technologies: Python, Pandas, CSV, Matplotlib
(No pie chart and no OS module are used.)
"""

from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = "priyanshi_tours_travel_packages.csv"
BOOKING_FILE = "bookings.csv"
BOOKING_COLUMNS = [
    "Booking_ID", "Booking_Date", "Customer_Name", "Destination",
    "Package_Name", "Transport_Mode", "Travellers",
    "Price_Per_Person_INR", "Total_Amount_INR",
]
TRANSPORT_MODES = ["Flight", "Train", "Bus", "Car"]

# ---------------------------------------------------------------------------
# Loading the data (CSV Reading -> read_csv)
# ---------------------------------------------------------------------------
df = pd.read_csv(DATA_FILE)

# Derived columns used for display and analysis
df["Hotel_Total_INR"] = df["Hotel_Cost_Per_Night_INR"] * (df["Duration_Days"] - 1)
df["Food_Total_INR"] = df["Food_Cost_Per_Day_INR"] * df["Duration_Days"]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def line(char="=", n=64):
    print(char * n)


def header(title):
    print()
    line()
    print(title.center(64))
    line()


def rupees(amount):
    return "Rs. {:,.0f}".format(amount)


def ask_int(prompt, low, high):
    """Keep asking until the user enters a whole number in [low, high]."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print("  Invalid input. Please enter a number from", low, "to", high)


def destination_list():
    """Series/DataFrame selection: one row per destination."""
    return df.drop_duplicates(subset="Destination_ID")[
        ["Destination_ID", "Destination", "State", "Duration_Days"]
    ].reset_index(drop=True)


def choose_destination():
    """Show the destination menu and return the chosen destination name
    (or None if the user goes back)."""
    dest = destination_list()
    print()
    for i, row in dest.iterrows():
        print("  {:>2}. {:<10} ({})".format(i + 1, row["Destination"], row["State"]))
    print("   0. Back")
    choice = ask_int("Select destination (0-{}): ".format(len(dest)), 0, len(dest))
    if choice == 0:
        return None
    return dest.loc[choice - 1, "Destination"]


# ---------------------------------------------------------------------------
# Option 1: Destinations
# ---------------------------------------------------------------------------
def show_destinations():
    header("DESTINATIONS")
    dest = destination_list()
    dest.index = range(1, len(dest) + 1)          # numbering from 1
    print(dest[["Destination", "State", "Duration_Days"]].to_string())
    print()
    print("Select a destination to explore its packages.")
    name = choose_destination()
    if name is not None:
        show_package_detail(name)


# ---------------------------------------------------------------------------
# Option 2: Travel Packages
# ---------------------------------------------------------------------------
def show_package_detail(destination):
    # Filtering: only rows of this destination
    sub = df[df["Destination"] == destination]
    first = sub.iloc[0]
    header("PACKAGE: " + first["Package_Name"].upper())
    print("Package ID range : {} to {}".format(sub["Package_ID"].iloc[0],
                                               sub["Package_ID"].iloc[-1]))
    print("Destination      : {}, {}".format(first["Destination"], first["State"]))
    print("Duration         : {} Days / {} Nights".format(
        first["Duration_Days"], first["Duration_Days"] - 1))
    print()
    print("Costs per person (same for every transport mode):")
    print("  Hotel ({} nights)  : {}".format(first["Duration_Days"] - 1,
                                           rupees(first["Hotel_Total_INR"])))
    print("  Food ({} days)     : {}".format(first["Duration_Days"],
                                           rupees(first["Food_Total_INR"])))
    print("  Sightseeing       :", rupees(first["Sightseeing_Cost_Per_Person_INR"]))
    print("  Other expenses    :", rupees(first["Other_Expenses_Per_Person_INR"]))
    print()
    print("Total cost and final price by transport mode:")
    table = sub[["Package_ID", "Transport_Mode", "Transport_Cost_Per_Person_INR",
                 "Estimated_Total_Cost_Per_Person_INR",
                 "Package_Price_Per_Person_INR", "Availability"]]
    table = table.rename(columns={
        "Transport_Cost_Per_Person_INR": "Transport",
        "Estimated_Total_Cost_Per_Person_INR": "Est_Total",
        "Package_Price_Per_Person_INR": "Final_Price",
    })
    print(table.to_string(index=False))
    print("\nFinal price = Estimated total cost + 15% agency service charge.")


def show_packages():
    header("TRAVEL PACKAGES")
    # Sorting: by price; cheapest (Bus) rate shown as the "starting price"
    bus = df[df["Transport_Mode"] == "Bus"].sort_values("Package_Price_Per_Person_INR")
    out = bus[["Package_ID", "Destination", "Package_Name", "Duration_Days",
               "Estimated_Total_Cost_Per_Person_INR",
               "Package_Price_Per_Person_INR"]].copy()
    out.columns = ["ID", "Destination", "Package", "Days", "Est_Total", "Price(by Bus)"]
    print("Starting prices per person (travelling by Bus), cheapest first:\n")
    print(out.to_string(index=False))
    print("\nEnter a destination to see the full cost breakup.")
    name = choose_destination()
    if name is not None:
        show_package_detail(name)


# ---------------------------------------------------------------------------
# Option 3: Transportation Facilities
# ---------------------------------------------------------------------------
def show_transport():
    header("TRANSPORTATION FACILITIES")
    print("Modes available: Flight, Train, Bus, Car")
    print("\n  1. Compare transport costs for one destination")
    print("  2. Transport cost table for all destinations")
    print("  0. Back")
    choice = ask_int("Enter choice (0-2): ", 0, 2)
    if choice == 1:
        name = choose_destination()
        if name is None:
            return
        sub = df[df["Destination"] == name]
        out = sub[["Transport_Mode", "Transport_Cost_Per_Person_INR",
                   "Package_Price_Per_Person_INR", "Availability"]]
        out = out.sort_values("Transport_Cost_Per_Person_INR")
        out.columns = ["Mode", "Transport_Cost", "Package_Price", "Availability"]
        print("\nTransport options for", name, "(per person):\n")
        print(out.to_string(index=False))
        ok = sub[sub["Availability"] == "Available"]
        cheap = ok.loc[ok["Transport_Cost_Per_Person_INR"].idxmin()]
        cost = ok.loc[ok["Transport_Cost_Per_Person_INR"].idxmax()]
        print("\nCheapest available mode : {} ({})".format(
            cheap["Transport_Mode"], rupees(cheap["Transport_Cost_Per_Person_INR"])))
        print("Costliest available mode: {} ({})".format(
            cost["Transport_Mode"], rupees(cost["Transport_Cost_Per_Person_INR"])))
    elif choice == 2:
        # pivot: rows = destination, columns = transport mode
        pivot = df.pivot(index="Destination", columns="Transport_Mode",
                         values="Transport_Cost_Per_Person_INR")[TRANSPORT_MODES]
        print("\nTransport cost per person (Rs.):\n")
        print(pivot.to_string())


# ---------------------------------------------------------------------------
# Option 4: Booking System (CSV Writing -> to_csv)
# ---------------------------------------------------------------------------
def load_bookings():
    try:
        return pd.read_csv(BOOKING_FILE)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame(columns=BOOKING_COLUMNS)


def booking_system():
    header("BOOKING SYSTEM")
    print("  1. Make a new booking")
    print("  2. View all bookings")
    print("  0. Back")
    choice = ask_int("Enter choice (0-2): ", 0, 2)
    if choice == 0:
        return
    if choice == 2:
        view_bookings()
        return

    # Step 1: name
    name = ""
    while name == "":
        name = input("\nEnter your name: ").strip().title()
        if name == "":
            print("  Name cannot be empty.")

    # Step 2: destination
    print("\nSelect your destination:")
    destination = choose_destination()
    if destination is None:
        print("Booking cancelled.")
        return

    # Step 3: package
    package_name = df[df["Destination"] == destination]["Package_Name"].iloc[0]
    days = df[df["Destination"] == destination]["Duration_Days"].iloc[0]
    print("\nPackage selected: {} ({} Days / {} Nights)".format(
        package_name, days, days - 1))

    # Step 4: transport (Filtering: only available packages)
    options = df[(df["Destination"] == destination) &
                 (df["Availability"] == "Available")].reset_index(drop=True)
    print("\nAvailable transport options:")
    for i, row in options.iterrows():
        print("  {}. {:<7} - {} per person".format(
            i + 1, row["Transport_Mode"], rupees(row["Package_Price_Per_Person_INR"])))
    pick = ask_int("Select transport (1-{}): ".format(len(options)), 1, len(options))
    chosen = options.loc[pick - 1]

    # Step 5: travellers
    travellers = ask_int("Number of travellers (1-20): ", 1, 20)

    # Step 6: total estimate (transport cost is part of the package price)
    price = int(chosen["Package_Price_Per_Person_INR"])
    total = price * travellers

    print()
    line("-")
    print("BOOKING SUMMARY")
    line("-")
    print("Customer    :", name)
    print("Package     :", package_name)
    print("Transport   :", chosen["Transport_Mode"])
    print("Travellers  :", travellers)
    print("Price/person:", rupees(price))
    print("TOTAL AMOUNT:", rupees(total))
    line("-")

    confirm = input("Confirm booking? (yes/no): ").strip().lower()
    if confirm not in ("yes", "y"):
        print("Booking cancelled. Nothing was saved.")
        return

    # Step 7: save booking to bookings.csv
    bookings = load_bookings()
    new_id = "B{:03d}".format(len(bookings) + 1)
    record = pd.DataFrame([{
        "Booking_ID": new_id,
        "Booking_Date": datetime.now().strftime("%d-%m-%Y"),
        "Customer_Name": name,
        "Destination": destination,
        "Package_Name": package_name,
        "Transport_Mode": chosen["Transport_Mode"],
        "Travellers": travellers,
        "Price_Per_Person_INR": price,
        "Total_Amount_INR": total,
    }], columns=BOOKING_COLUMNS)
    bookings = pd.concat([bookings, record], ignore_index=True)
    bookings.to_csv(BOOKING_FILE, index=False)

    print("\nBooking confirmed! Your Booking ID is", new_id)
    print("(This is a simulated booking - no real payment is taken.)")


def view_bookings():
    bookings = load_bookings()
    header("ALL BOOKINGS")
    if bookings.empty:
        print("No bookings have been made yet.")
        return
    print(bookings.to_string(index=False))
    print("\nTotal bookings :", len(bookings))
    print("Total revenue  :", rupees(bookings["Total_Amount_INR"].sum()))


# ---------------------------------------------------------------------------
# Option 5: Package Analysis (Pandas + Matplotlib)
# ---------------------------------------------------------------------------
def text_analysis():
    header("PACKAGE ANALYSIS")
    avail = df[df["Availability"] == "Available"]
    col = "Package_Price_Per_Person_INR"

    cheapest = avail.loc[avail[col].idxmin()]
    costliest = avail.loc[avail[col].idxmax()]
    print("Cheapest package       : {} by {} -> {}".format(
        cheapest["Package_Name"], cheapest["Transport_Mode"], rupees(cheapest[col])))
    print("Most expensive package : {} by {} -> {}".format(
        costliest["Package_Name"], costliest["Transport_Mode"], rupees(costliest[col])))
    print("Average package price  :", rupees(avail[col].mean()))
    print("Minimum / Maximum      : {} / {}".format(rupees(avail[col].min()),
                                                    rupees(avail[col].max())))

    print("\nAverage transport cost per person by mode:")
    print(avail.groupby("Transport_Mode")["Transport_Cost_Per_Person_INR"]
          .mean().round(0).sort_values().to_string())

    print("\nAverage hotel vs food expenses (whole trip, per destination):")
    hf = df.drop_duplicates(subset="Destination_ID")[
        ["Destination", "Hotel_Total_INR", "Food_Total_INR"]].set_index("Destination")
    print(hf.to_string())
    print("Average hotel:", rupees(hf["Hotel_Total_INR"].mean()),
          "| Average food:", rupees(hf["Food_Total_INR"].mean()))

    avg_dest = avail.groupby("Destination")[col].mean()
    print("\nMost economical destination (lowest average price):",
          avg_dest.idxmin(), "-", rupees(avg_dest.min()))
    print("Most expensive destination (highest average price):",
          avg_dest.idxmax(), "-", rupees(avg_dest.max()))

    print("\nStatistical summary of package prices (describe):")
    print(avail[col].describe().round(2).to_string())


def graph_package_comparison():
    """Bar graph: package price by destination for each transport mode."""
    pivot = df.pivot(index="Destination", columns="Transport_Mode",
                     values="Package_Price_Per_Person_INR")[TRANSPORT_MODES]
    ax = pivot.plot(kind="bar", figsize=(11, 6), width=0.8)
    ax.set_title("Package Price Comparison by Destination and Transport")
    ax.set_xlabel("Destination")
    ax.set_ylabel("Price per Person (Rs.)")
    ax.legend(title="Transport")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("Graphs/package_comparison.png", dpi=120)
    plt.show()


def graph_destination_cost():
    """Line graph: expense heads across destinations."""
    d = df.drop_duplicates(subset="Destination_ID").set_index("Destination")
    plt.figure(figsize=(11, 6))
    plt.plot(d.index, d["Hotel_Total_INR"], marker="o", label="Hotel")
    plt.plot(d.index, d["Food_Total_INR"], marker="s", label="Food")
    plt.plot(d.index, d["Sightseeing_Cost_Per_Person_INR"], marker="^", label="Sightseeing")
    plt.plot(d.index, d["Other_Expenses_Per_Person_INR"], marker="d", label="Other")
    plt.title("Expense Comparison Across Destinations")
    plt.xlabel("Destination")
    plt.ylabel("Cost per Person (Rs.)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("Graphs/destination_cost.png", dpi=120)
    plt.show()


def graph_travel_analysis():
    """Histogram: distribution of package prices."""
    avail = df[df["Availability"] == "Available"]
    plt.figure(figsize=(10, 6))
    plt.hist(avail["Package_Price_Per_Person_INR"], bins=8,
             color="steelblue", edgecolor="black")
    plt.title("Distribution of Travel Package Prices")
    plt.xlabel("Package Price per Person (Rs.)")
    plt.ylabel("Number of Packages")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("Graphs/travel_analysis.png", dpi=120)
    plt.show()


def package_analysis():
    while True:
        header("PACKAGE ANALYSIS MENU")
        print("  1. Text analysis (cheapest, average, comparisons)")
        print("  2. Bar graph       - package price comparison")
        print("  3. Line graph      - expense comparison by destination")
        print("  4. Histogram       - distribution of package prices")
        print("  0. Back to main menu")
        choice = ask_int("Enter choice (0-4): ", 0, 4)
        if choice == 0:
            return
        elif choice == 1:
            text_analysis()
        elif choice == 2:
            graph_package_comparison()
            print("Saved: Graphs/package_comparison.png")
        elif choice == 3:
            graph_destination_cost()
            print("Saved: Graphs/destination_cost.png")
        elif choice == 4:
            graph_travel_analysis()
            print("Saved: Graphs/travel_analysis.png")


# ---------------------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------------------
def main():
    while True:
        print()
        line("*")
        print("PRIYANSHI TOURS AND TRAVEL".center(64))
        print("YOUR JOURNEY, OUR RESPONSIBILITY".center(64))
        line("*")
        print("\nMAIN MENU")
        print("1. Destinations")
        print("2. Travel Packages")
        print("3. Transportation Facilities")
        print("4. Booking System")
        print("5. Package Analysis")
        print("6. Exit")
        choice = ask_int("Enter your choice (1-6): ", 1, 6)

        if choice == 1:
            show_destinations()
        elif choice == 2:
            show_packages()
        elif choice == 3:
            show_transport()
        elif choice == 4:
            booking_system()
        elif choice == 5:
            package_analysis()
        else:
            print("\nThank you for choosing Priyanshi Tours and Travel.")
            print("Have a safe and happy journey!")
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput closed. Exiting the application safely.")
