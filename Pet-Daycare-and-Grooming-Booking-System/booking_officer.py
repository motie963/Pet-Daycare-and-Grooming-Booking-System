import os
from core import generate_id

def record_exists(file_name, record_id):
    if not os.path.exists(file_name):
        return False

    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) > 0 and parts[0] == record_id:
                return True
    return False


def register_owner():
    owner_id = generate_id("data/owners.txt", "O")
    name = input("Enter owner name: ")
    phone = input("Enter phone number: ")

    with open("data/owners.txt", "a", encoding="utf-8") as file:
        file.write(f"{owner_id}|{name}|{phone}\n")

    print(f"Owner registered with ID: {owner_id}")

def create_booking():
    pet_id = input("Enter pet ID: ")

    if not record_exists("data/pets.txt", pet_id):
        print("Pet not found!")
        return

    booking_id = generate_id("data/bookings.txt", "B")
    service = input("Enter service (Daycare/Grooming): ")
    date = input("Enter date (YYYY-MM-DD): ")

    with open("data/bookings.txt", "a", encoding="utf-8") as file:
        file.write(f"{booking_id}|{pet_id}|{service}|{date}|Confirmed\n")

    print(f"Booking created with ID: {booking_id}")


def cancel_booking():
    booking_id = input("Enter booking ID to cancel: ")

    if not os.path.exists("data/bookings.txt"):
        print("No bookings file found.")
        return

    updated_lines = []
    found = False

    with open("data/bookings.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) >= 5 and parts[0] == booking_id:
                parts[4] = "Cancelled"
                line = "|".join(parts) + "\n"
                found = True
            updated_lines.append(line)

    with open("data/bookings.txt", "w", encoding="utf-8") as file:
        file.writelines(updated_lines)

    if found:
        print("Booking cancelled.")
    else:
        print("Booking not found.")


def reschedule_booking():
    booking_id = input("Enter booking ID to reschedule: ")
    new_date = input("Enter new date (YYYY-MM-DD): ")

    if not os.path.exists("data/bookings.txt"):
        print("No bookings file found.")
        return

    updated_lines = []
    found = False

    with open("data/bookings.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) >= 5 and parts[0] == booking_id:
                parts[3] = new_date
                parts[4] = "Rescheduled"
                line = "|".join(parts) + "\n"
                found = True
            updated_lines.append(line)

    with open("data/bookings.txt", "w", encoding="utf-8") as file:
        file.writelines(updated_lines)

    if found:
        print("Booking rescheduled.")
    else:
        print("Booking not found.")


def view_bookings():
    if not os.path.exists("data/bookings.txt"):
        print("No bookings available.")
        return

    print("\n--- Booking List ---")
    with open("data/bookings.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


def booking_menu():
    while True:
        print("\n--- Booking Menu ---")
        print("1. Register Owner")
        print("2. Register Pet")
        print("3. Create Booking")
        print("4. Cancel Booking")
        print("5. Reschedule Booking")
        print("6. View Booking")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_owner()
        elif choice == "2":
            register_pet()
        elif choice == "3":
            create_booking()
        elif choice == "4":
            cancel_booking()
        elif choice == "5":
            reschedule_booking()
        elif choice == "6":
            view_bookings()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


def find_owner_by_phone(phone):
    if not os.path.exists("data/owners.txt"):
        return None

    with open("data/owners.txt", "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) >= 3 and parts[2] == phone:
                return parts[0], parts[1], parts[2]
    return None


def register_pet():
    print("\n--- Register Pet ---")
    print("1. Existing Owner")
    print("2. New Owner")

    owner_choice = input("Enter choice: ")

    if owner_choice == "1":
        phone = input("Enter owner phone number: ")
        owner = find_owner_by_phone(phone)

        if owner is None:
            print("Owner not found.")
            return

        owner_id, owner_name, phone = owner
        print(f"Owner found: {owner_name} ({owner_id})")

    elif owner_choice == "2":
        owner_id = generate_id("data/owners.txt", "O")
        owner_name = input("Enter owner name: ")
        phone = input("Enter phone number: ")

        with open("data/owners.txt", "a", encoding="utf-8") as file:
            if os.path.getsize("data/owners.txt") > 0:
                file.write("\n")
            file.write(f"{owner_id}|{owner_name}|{phone}")

        print(f"Owner registered with ID: {owner_id}")

    else:
        print("Invalid choice.")
        return

    pet_id = generate_id("data/pets.txt", "P")
    pet_name = input("Enter pet name: ")
    pet_type = input("Enter pet type: ")

    with open("data/pets.txt", "a", encoding="utf-8") as file:
        if os.path.getsize("data/pets.txt") > 0:
            file.write("\n")
        file.write(f"{pet_id}|{owner_id}|{pet_name}|{pet_type}")

    print(f"Pet registered with ID: {pet_id}")


if __name__ == "__main__":
    booking_menu()