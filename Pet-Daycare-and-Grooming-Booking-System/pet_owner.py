#updated for pushing 1

def pet_owner_menu():
    while True:
        print("\n===== PET OWNER MENU =====")
        print("1. View Available Services")
        print("2. View Available Booking Slots")
        print("3. Request Booking")
        print("4. View My Booking History")
        print("5. View Payment / Invoice")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            view_services()

        elif choice == "2":
            view_available_slots()

        elif choice == "3":
            request_booking()

        elif choice == "4":
            view_booking_history()

        elif choice == "5":
            view_invoice()

        elif choice == "6":
            break

        else:
            print("Invalid choice.")

def view_services():
    print("\n--- Available Services ---")

    try:
        with open("data/services.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("services.txt not found.")

def view_available_slots():
    print("\n--- Available Booking Slots ---")

    try:
        with open("data/booking_slots.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("booking_slots.txt not found.")

def request_booking():
    phone = input("Enter your phone number: ").strip()

    owner_id = None
    owner_name = None

    try:
        with open("data/owners.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) >= 3 and parts[2].strip() == phone:
                    owner_id = parts[0].strip()
                    owner_name = parts[1].strip()
                    break

    except FileNotFoundError:
        print("owners.txt not found.")
        return

    if owner_id is None:
        print("Owner not found.")
        return

    print(f"\nWelcome, {owner_name}!")

    affiliated_pets = []

    try:
        with open("data/pets.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) >= 4 and parts[1].strip() == owner_id:
                    affiliated_pets.append(parts)

    except FileNotFoundError:
        print("pets.txt not found.")
        return

    if not affiliated_pets:
        print("No pets found for this owner.")
        return

    print("\n--- Your Pets ---")
    for i, pet in enumerate(affiliated_pets, start=1):
        print(f"{i}. {pet[2]} ({pet[3]})")

    choice = input("Select pet number: ").strip()

    if not choice.isdigit():
        print("Invalid choice.")
        return

    choice = int(choice)

    if choice < 1 or choice > len(affiliated_pets):
        print("Invalid choice.")
        return

    pet_id = affiliated_pets[choice - 1][0]
    pet_name = affiliated_pets[choice - 1][2]

    print(f"Selected Pet: {pet_name}")

    print("\n--- Available Services ---")
    try:
        with open("data/services.txt", "r", encoding="utf-8") as file:
            services = []
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 4:
                    services.append(parts)

        if not services:
            print("No services available.")
            return

        for i, service in enumerate(services, start=1):
            print(f"{i}. {service[1]} - RM {service[2]}")

    except FileNotFoundError:
        print("services.txt not found.")
        return

    service_choice = input("Select service number: ").strip()

    if not service_choice.isdigit():
        print("Invalid choice.")
        return

    service_choice = int(service_choice)

    if service_choice < 1 or service_choice > len(services):
        print("Invalid choice.")
        return

    service_id = services[service_choice - 1][0]
    service_name = services[service_choice - 1][1]

    date = input("Enter date (YYYY-MM-DD): ").strip()
    time = input("Enter time: ").strip()

    booking_record = f"{owner_id}|{pet_id}|{service_id}|{date}|{time}|Requested\n"

    with open("data/bookings.txt", "a", encoding="utf-8") as file:
        file.write(booking_record)

    print("\nBooking request submitted successfully.")
    print(f"Owner: {owner_name}")
    print(f"Pet: {pet_name}")
    print(f"Service: {service_name}")

def view_booking_history():
    phone = input("Enter your phone number: ").strip()

    owner_id = None

    try:
        with open("data/owners.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 3 and parts[2].strip() == phone:
                    owner_id = parts[0].strip()
                    break
    except FileNotFoundError:
        print("owners.txt not found.")
        return

    if owner_id is None:
        print("Owner not found.")
        return

    pet_ids = []

    try:
        with open("data/pets.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 4 and parts[1].strip() == owner_id:
                    pet_ids.append(parts[0].strip())
    except FileNotFoundError:
        print("pets.txt not found.")
        return

    if not pet_ids:
        print("No pets found for this owner.")
        return

    print("\n--- Your Bookings ---")
    found = False

    try:
        with open("data/bookings.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 2 and parts[1].strip() in pet_ids:
                    print(line.strip())
                    found = True
    except FileNotFoundError:
        print("bookings.txt not found.")
        return

    if not found:
        print("No bookings found.")

def view_invoice():
    phone = input("Enter your phone number: ").strip()

    owner_id = None

    try:
        with open("data/owners.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 3 and parts[2].strip() == phone:
                    owner_id = parts[0].strip()
                    break
    except FileNotFoundError:
        print("owners.txt not found.")
        return

    if owner_id is None:
        print("Owner not found.")
        return

    pet_ids = []
    booking_ids = []

    try:
        with open("data/pets.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 4 and parts[1].strip() == owner_id:
                    pet_ids.append(parts[0].strip())
    except FileNotFoundError:
        print("pets.txt not found.")
        return

    if not pet_ids:
        print("No pets found for this owner.")
        return

    try:
        with open("data/bookings.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 2 and parts[1].strip() in pet_ids:
                    booking_ids.append(parts[0].strip())
    except FileNotFoundError:
        print("bookings.txt not found.")
        return

    print("\n--- Payment Records ---")
    found = False

    try:
        with open("data/payments.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 2 and parts[1].strip() in booking_ids:
                    print(line.strip())
                    found = True
    except FileNotFoundError:
        print("payments.txt not found.")
        return

    if not found:
        print("No payment records found.")
