#updated for pushing 1

def check_today_prep():
    print("\n--- PREPARING STATIONS ---")

    found = False

    try:
        with open("data/booking_slots.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if "|" in line:
                    parts = line.split("|")

                    if len(parts) >= 4 and parts[3] == "Available":
                        print("Slot ID:", parts[0])
                        print("Date:", parts[1])
                        print("Session:", parts[2])
                        print("Status:", parts[3])
                        print("-" * 20)
                        found = True

        if not found:
            print("No available stations found.")

    except FileNotFoundError:
        print("booking_slots.txt not found.")


def show_medical_alerts():
    print("\n--- MEDICAL ALERTS (SPECIAL CARE) ---")

    found = False

    try:
        with open("data/alerts.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) >= 3:
                    print("ID:", parts[0])
                    print("Pet ID:", parts[1])
                    print("Alert:", parts[2])
                    print("-" * 20)

                    found = True

        if not found:
            print("No medical alerts found.")

    except FileNotFoundError:
        print("Alerts file not found.")


def overdue():
    print("\n--- CHECKING OVERDUE AND SPECIAL REQUEST ---")

    found = False

    try:
        with open("data/care_logs.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) >= 4 and (parts[3] == "Overdue" or parts[3] == "Special Request"):
                    print("Pet ID:", parts[0])
                    print("Scheduled Out:", parts[1])
                    print("Actual Out:", parts[2])
                    print("Status:", parts[3])
                    print("-" * 20)
                    found = True

        if not found:
            print("No overdue pets or special requests.")

    except FileNotFoundError:
        print("care_logs.txt not found.")


def facility_menu():
    while True:
        print("\nWelcome to Pet Daycare and Grooming!")
        print("==============================")
        print("     FACILITY ASSISTANT MENU")
        print("==============================")
        print("1. Station Prep (Daycare/Grooming)")
        print("2. View Medical Alerts and Special Care")
        print("3. Overdue and Special Request")
        print("4. Back to Main Menu")

        choice = input("\nWhat would you like to do? ")

        if choice == "1":
            check_today_prep()
        elif choice == "2":
            show_medical_alerts()
        elif choice == "3":
            overdue()
        elif choice == "4":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please pick 1-4.")


if __name__ == "__main__":
    facility_menu()