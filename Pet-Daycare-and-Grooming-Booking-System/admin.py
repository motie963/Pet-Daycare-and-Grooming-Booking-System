#updated for pushing 1

def admin_menu():
    while True:
        print("\n===== SYSTEM ADMINISTRATOR MENU =====")
        print("1. Manage Pet Records")
        print("2. Manage Service Options")
        print("3. View All System Data")
        print("4. Generate Service Report")
        print("5. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            manage_pet_records()
        elif choice == "2":
            manage_service_options()
        elif choice == "3":
            view_all_data()
        elif choice == "4":
            generate_service_report()
        elif choice == "5":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

def manage_pet_records():
    while True:
        print("\n--- Manage Pet Records ---")
        print("1. Add Pet")
        print("2. Update Pet")
        print("3. Delete Pet")
        print("4. View Pets")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            add_pet()
        elif choice == "2":
            update_pet()
        elif choice == "3":
            delete_pet()
        elif choice == "4":
            view_pets()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def manage_service_options():
    while True:
        print("\n--- Manage Services ---")
        print("1. Add Service")
        print("2. Update Service")
        print("3. Delete Service")
        print("4. View Services")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            add_service()

        elif choice == "2":
            update_service()

        elif choice == "3":
            delete_service()

        elif choice == "4":
            view_services()

        elif choice == "5":
            break

def update_service():
    service_id = input("Enter Service ID to update: ")

    services = []

    with open("data/services.txt", "r") as file:
        for line in file:
            parts = line.strip().split("|")

            if parts[0] == service_id:
                print("Service found.")
                name = input("Enter new service name: ")
                price = input("Enter new price: ")
                capacity = input("Enter new capacity: ")

                parts[1] = name
                parts[2] = price
                parts[3] = capacity

            services.append("|".join(parts))

    with open("data/services.txt", "w") as file:
        for service in services:
            file.write(service + "\n")

    print("Service updated successfully.")

def delete_service():
    service_id = input("Enter Service ID to delete: ")

    services = []
    found = False

    with open("data/services.txt", "r") as file:
        for line in file:
            parts = line.strip().split("|")

            if parts[0] == service_id:
                found = True
                print("Service deleted.")
                continue

            services.append(line.strip())

    if not found:
        print("Service ID not found.")
        return

    with open("data/services.txt", "w") as file:
        for service in services:
            file.write(service + "\n")

def view_services():
    print("\n----- Available Services -----")

    try:
        with open("data/services.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if len(parts) != 4:
                    print("Invalid service record:", line)
                    continue

                service_id = parts[0]
                name = parts[1]
                price = parts[2]
                capacity = parts[3]

                print(f"Service ID: {service_id}")
                print(f"Service Name: {name}")
                print(f"Price: RM {price}")
                print(f"Capacity: {capacity}")
                print("-" * 30)

    except FileNotFoundError:
        print("No services found.")

def view_all_data():

    print("\n===== SYSTEM DATA =====")

    files = {
        "Owners": "data/owners.txt",
        "Pets": "data/pets.txt",
        "Services": "data/services.txt",
        "Bookings": "data/bookings.txt",
        "Payments": "data/payments.txt"
    }

    for title, path in files.items():

        print(f"\n--- {title} ---")

        try:
            with open(path, "r") as file:
                data = file.readlines()

                if not data:
                    print("No records found.")
                else:
                    for line in data:
                        print(line.strip())

        except FileNotFoundError:
            print("File not found.")

def add_service():
    service_id = generate_id("data/services.txt", "S")
    name = input("Enter service name: ")
    price = input("Enter price: ")
    capacity = input("Enter capacity: ")

    with open("data/services.txt", "a", encoding="utf-8") as file:
        file.write(f"{service_id}|{name}|{price}|{capacity}\n")

    print("Service added successfully.")

def add_pet():
    owner_id = generate_id("data/owners.txt", "O")
    pet_id = generate_id("data/pets.txt", "P")

    print("\nGenerated Owner ID:", owner_id)
    print("Generated Pet ID:", pet_id)

    owner_name = input("Enter Owner Name: ")
    phone = input("Enter Phone Number: ")
    pet_name = input("Enter Pet Name: ")
    pet_type = input("Enter Pet Type: ")

    with open("data/owners.txt", "a", encoding="utf-8") as owner_file:
        owner_file.write(f"{owner_id}|{owner_name}|{phone}\n")

    import os
    pet_file_path = "data/pets.txt"
    needs_newline = os.path.exists(pet_file_path) and os.path.getsize(pet_file_path) > 0

    with open(pet_file_path, "a", encoding="utf-8") as pet_file:
        if needs_newline:
            pet_file.write("\n")
        pet_file.write(f"{pet_id}|{owner_id}|{pet_name}|{pet_type}")

    print("Owner and pet added successfully.")

    print("Pet added successfully.")

def view_pets():
    print("\n----- Pet Records -----")

    try:
        with open("data/pets.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) != 4:
                    print("Invalid record:", line.strip())
                    continue

                pet_id = parts[0]
                owner_id = parts[1]
                pet_name = parts[2]
                pet_type = parts[3]

                print(f"Pet ID: {pet_id}")
                print(f"Owner ID: {owner_id}")
                print(f"Pet Name: {pet_name}")
                print(f"Pet Type: {pet_type}")
                print("-" * 30)

    except FileNotFoundError:
        print("No pet records found.")

def update_pet():

    pet_id = input("Enter Pet ID to update: ")

    pets = []
    found = False

    with open("data/pets.txt", "r") as file:

        for line in file:

            parts = line.strip().split("|")

            if parts[0] == pet_id:

                found = True

                owner_id = input("Enter new Owner ID: ")
                pet_name = input("Enter new Pet Name: ")
                pet_type = input("Enter new Pet Type: ")

                parts[1] = owner_id
                parts[2] = pet_name
                parts[3] = pet_type

            pets.append("|".join(parts))

    if not found:
        print("Pet ID not found.")
        return

    with open("data/pets.txt", "w") as file:
        for pet in pets:
            file.write(pet + "\n")

    print("Pet updated successfully.")

def delete_pet():

    pet_id = input("Enter Pet ID to delete: ")

    pets = []
    found = False

    with open("data/pets.txt", "r") as file:

        for line in file:

            parts = line.strip().split("|")

            if parts[0] == pet_id:
                found = True
                print("Pet deleted.")
                continue

            pets.append(line.strip())

    if not found:
        print("Pet ID not found.")
        return

    with open("data/pets.txt", "w") as file:
        for pet in pets:
            file.write(pet + "\n")

from core import generate_id

def add_owner():

    owner_id = generate_id("data/owners.txt", "O")

    name = input("Enter Owner Name: ")
    phone = input("Enter Phone Number: ")

    with open("data/owners.txt", "a") as file:
        file.write(f"{owner_id}|{name}|{phone}\n")

    print("Owner added successfully.")
    print("Owner ID:", owner_id)

def generate_service_report():

    print("\n===== SERVICE REPORT =====")

    total_bookings = 0
    service_counts = {}
    status_counts = {}

    with open("data/bookings.txt", "r", encoding="utf-8") as file:
        for line in file:

            line = line.strip()

            if not line:
                continue

            parts = line.split("|")

            if len(parts) < 9:
                continue

            service = parts[5]
            status = parts[8]

            total_bookings += 1

            service_counts[service] = service_counts.get(service, 0) + 1
            status_counts[status] = status_counts.get(status, 0) + 1

    print("Total bookings:", total_bookings)

    print("\nBookings per service:")
    for s, count in service_counts.items():
        print(s, ":", count)

    print("\nStatus summary:")
    for s, count in status_counts.items():
        print(s, ":", count)