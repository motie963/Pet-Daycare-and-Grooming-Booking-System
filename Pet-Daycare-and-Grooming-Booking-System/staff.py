#updated for pushing 1

from core import safe_read_file, generate_id


def view_today_bookings():
    print("\n--- TODAY'S BOOKINGS ---")

    records = safe_read_file("data/bookings.txt")

    if not records:
        print("No bookings found.")
        return

    for line in records:
        parts = line.strip().split("|")

        if len(parts) == 5:
            # Format: BookingID|PetID|Service|Date|Status
            print("Booking ID:", parts[0])
            print("Pet ID:", parts[1])
            print("Service:", parts[2])
            print("Date:", parts[3])
            print("Status:", parts[4])

        elif len(parts) == 6:
            # Format: BookingID|PetID|Service|Date|Time|Status
            print("Booking ID:", parts[0])
            print("Pet ID:", parts[1])
            print("Service:", parts[2])
            print("Date:", parts[3])
            print("Time:", parts[4])
            print("Status:", parts[5])

        elif len(parts) == 7:
            # Format: BookingID|PetID|Service|Date|Rescheduled/Status|Time|Status
            print("Booking ID:", parts[0])
            print("Pet ID:", parts[1])
            print("Service:", parts[2] if parts[2] else "N/A")
            print("Date:", parts[3])
            print("Booking Note:", parts[4])
            print("Time:", parts[5])
            print("Status:", parts[6])

        else:
            print("Invalid booking record:", line.strip())

        print("-" * 25)


def update_pet_care_status():
    booking_id = input("Enter Booking ID: ").strip()
    pet_id = input("Enter Pet ID: ").strip()
    status = input("Enter care status (Checked In / Grooming / Feeding / Ready for Pickup / Completed): ").strip()
    time = input("Enter time: ").strip()

    # 1. Save to care_logs.txt
    log_id = generate_id("data/care_logs.txt", "CL")
    record = f"{log_id}|{booking_id}|{pet_id}|{status}|{time}\n"

    with open("data/care_logs.txt", "a", encoding="utf-8") as file:
        file.write(record)

    # 2. Update bookings.txt status too
    updated_lines = []
    found = False

    with open("data/bookings.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) >= 5 and parts[0] == booking_id and parts[1] == pet_id:
                parts[-1] = status
                line = "|".join(parts) + "\n"
                found = True

            updated_lines.append(line)

    with open("data/bookings.txt", "w", encoding="utf-8") as file:
        file.writelines(updated_lines)

    if found:
        print("Pet care status updated successfully.")
    else:
        print("Care log saved, but booking record was not found.")


def add_care_log():
    print("\n--- ADD CARE LOG ---")

    pet_id = input("Enter Pet ID: ")
    scheduled = input("Scheduled Out Time (HH:MM): ")
    actual = input("Actual Out Time (HH:MM): ")
    status = input("Status (Completed / Overdue / Special Request): ")

    record = f"{pet_id}|{scheduled}|{actual}|{status}\n"

    with open("data/care_logs.txt", "a") as file:
        file.write(record)

    print("Care log added successfully.")


def generate_staff_summary():
    print("\n--- STAFF SUMMARY REPORT ---")

    records = safe_read_file("data/care_logs.txt")

    if not records:
        print("No care logs found.")
        return

    total_logs = len(records)
    completed_count = 0
    grooming_count = 0
    feeding_count = 0
    ready_count = 0

    for line in records:
        if "Completed" in line:
            completed_count += 1
        if "Grooming" in line:
            grooming_count += 1
        if "Feeding" in line:
            feeding_count += 1
        if "Ready for Pickup" in line:
            ready_count += 1

    print("Total Care Logs:", total_logs)
    print("Completed Entries:", completed_count)
    print("Grooming Entries:", grooming_count)
    print("Feeding Entries:", feeding_count)
    print("Ready for Pickup Entries:", ready_count)


def staff_menu():
    while True:
        print("\n===== GROOMING / DAYCARE STAFF MENU =====")
        print("1. View Today's Bookings")
        print("2. Update Pet Care Status")
        print("3. Add Care Log")
        print("4. Generate Staff Summary")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            view_today_bookings()
        elif choice == "2":
            update_pet_care_status()
        elif choice == "3":
            add_care_log()
        elif choice == "4":
            generate_staff_summary()
        elif choice == "5":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    staff_menu()



