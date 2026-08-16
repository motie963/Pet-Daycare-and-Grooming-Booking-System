#updated for pushing 1


import admin
import booking_officer
import facility
import pet_owner
import staff
def main_menu():
    while True:

        print("\n===== PET GROOMING & DAYCARE SYSTEM =====")
        print("1. System Administrator")
        print("2. Booking Officer")
        print("3. Pet Owner")
        print("4. Grooming Staff")
        print("5. Facility Assistant")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            admin.admin_menu()

        elif choice == "2":
            booking_officer.booking_menu()

        elif choice == "3":
            pet_owner.pet_owner_menu()

        elif choice == "4":
            staff.staff_menu()

        elif choice == "5":
            facility.facility_menu()

        elif choice == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
