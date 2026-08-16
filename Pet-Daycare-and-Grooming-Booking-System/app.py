from core import generate_id

import streamlit as st
from pathlib import Path

#updated for pushing 1

DATA_DIR = Path("data")
OWNERS_FILE = DATA_DIR / "owners.txt"
PETS_FILE = DATA_DIR / "pets.txt"
SERVICES_FILE = DATA_DIR / "services.txt"
BOOKINGS_FILE = DATA_DIR / "bookings.txt"
BOOKING_SLOTS_FILE = DATA_DIR / "booking_slots.txt"
PAYMENTS_FILE = DATA_DIR / "payments.txt"
CARE_LOGS_FILE = DATA_DIR / "care_logs.txt"
ALERTS_FILE = DATA_DIR / "alerts.txt"

st.set_page_config(page_title="Pet Daycare & Grooming System", layout="wide")
st.title("Pet Daycare & Grooming Booking System")

role = st.sidebar.selectbox(
    "Choose Role",
    [
        "System Administrator",
        "Booking Officer",
        "Pet Owner",
        "Grooming Staff",
        "Facility Assistant",
    ],
)


def read_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def append_line(path, line):
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def overwrite_lines(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.rstrip("\n") + "\n")


def parse_pipe_file(path, min_parts=1):
    rows = []
    for line in read_lines(path):
        parts = line.split("|")
        if len(parts) >= min_parts:
            rows.append(parts)
    return rows


def generate_id(path, prefix):
    rows = read_lines(path)
    max_num = 0

    for line in rows:
        first = line.split("|")[0].strip()
        if first.startswith(prefix):
            suffix = first[len(prefix):]
            if suffix.isdigit():
                max_num = max(max_num, int(suffix))

    return f"{prefix}{max_num + 1:03d}"

st.set_page_config(page_title="Pet Daycare & Grooming System", layout="wide")

DATA_BOOKINGS = "data/bookings.txt"
DATA_OWNERS = "data/owners.txt"
DATA_PETS = "data/pets.txt"
DATA_SERVICES = "data/services.txt"


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_booking(owner_id, pet_id, service_id, date, time, status="Requested"):
    booking_id = generate_id(DATA_BOOKINGS, "B")
    record = f"{booking_id}|{owner_id}|{pet_id}|{service_id}|{date}|{time}|{status}\n"

    with open(DATA_BOOKINGS, "a", encoding="utf-8") as file:
        file.write(record)

    return booking_id


def get_owners():
    owners = []
    for line in read_file(DATA_OWNERS):
        parts = line.split("|")
        if len(parts) >= 3:
            owners.append({
                "owner_id": parts[0],
                "name": parts[1],
                "phone": parts[2]
            })
    return owners


def get_pets():
    pets = []
    for line in read_file(DATA_PETS):
        parts = line.split("|")
        if len(parts) >= 4:
            pets.append({
                "pet_id": parts[0],
                "owner_id": parts[1],
                "pet_name": parts[2],
                "pet_type": parts[3]
            })
    return pets


def get_services():
    services = []
    for line in read_file(DATA_SERVICES):
        parts = line.split("|")
        if len(parts) >= 4:
            services.append({
                "service_id": parts[0],
                "service_name": parts[1],
                "price": parts[2],
                "capacity": parts[3]
            })
    return services


st.title("Pet Daycare & Grooming Booking System")

role = st.sidebar.selectbox(
    "Choose Role",
    ["Pet Owner", "Booking Officer", "Staff", "Facility Assistant", "Admin"]
)

if role == "Pet Owner":
    st.header("Request Booking")

    owners = get_owners()
    pets = get_pets()
    services = get_services()

    if not owners:
        st.warning("No owners found.")
    else:
        owner_options = {
            f"{o['name']} ({o['phone']})": o["owner_id"]
            for o in owners
        }
        selected_owner_label = st.selectbox("Select Owner", list(owner_options.keys()))
        selected_owner_id = owner_options[selected_owner_label]

        owner_pets = [p for p in pets if p["owner_id"] == selected_owner_id]

        if not owner_pets:
            st.warning("No pets found for this owner.")
        else:
            pet_options = {
                f"{p['pet_name']} ({p['pet_type']})": p["pet_id"]
                for p in owner_pets
            }
            selected_pet_label = st.selectbox("Select Pet", list(pet_options.keys()))
            selected_pet_id = pet_options[selected_pet_label]

            service_options = {
                f"{s['service_name']} - RM {s['price']}": s["service_id"]
                for s in services
            }
            selected_service_label = st.selectbox("Select Service", list(service_options.keys()))
            selected_service_id = service_options[selected_service_label]

            booking_date = st.date_input("Select Date")
            booking_time = st.text_input("Enter Time", "12:00")

            if st.button("Submit Booking"):
                booking_id = save_booking(
                    selected_owner_id,
                    selected_pet_id,
                    selected_service_id,
                    str(booking_date),
                    booking_time
                )
                st.success(f"Booking submitted successfully. Booking ID: {booking_id}")

elif role == "Booking Officer":
    st.header("View Bookings")
    bookings = read_file(DATA_BOOKINGS)
    if bookings:
        for line in bookings:
            st.write(line)
    else:
        st.info("No bookings found.")

elif role == "Staff":
    st.header("Care Logs / Staff Area")
    st.write("You can add staff actions here later.")

elif role == "Facility Assistant":
    st.header("Facility Assistant")
    st.write("You can show slots, alerts, and overdue records here later.")

elif role == "Admin":
    st.header("Admin Panel")
    st.write("You can manage pets, owners, and services here later.")

if role == "Pet Owner":
    st.header("Pet Owner")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "View Services",
        "View Booking Slots",
        "Request Booking",
        "Booking History",
        "Invoice / Payment"
    ])

    with tab1:
        services = parse_pipe_file(SERVICES_FILE, min_parts=4)
        if services:
            for s in services:
                st.write({
                    "Service ID": s[0],
                    "Name": s[1],
                    "Price": s[2],
                    "Capacity": s[3],
                })
        else:
            st.info("No services found.")

if role == "Pet Owner":
    st.header("Pet Owner")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "View Services",
        "View Booking Slots",
        "Request Booking",
        "Booking History",
        "Invoice / Payment"
    ])

    with tab1:
        services = parse_pipe_file(SERVICES_FILE, min_parts=4)
        if services:
            for s in services:
                st.write({
                    "Service ID": s[0],
                    "Name": s[1],
                    "Price": s[2],
                    "Capacity": s[3],
                })
        else:
            st.info("No services found.")

with tab2:
        slots = parse_pipe_file(BOOKING_SLOTS_FILE, min_parts=4)
        if slots:
            for slot in slots:
                st.write({
                    "Slot ID": slot[0],
                    "Date": slot[1],
                    "Session": slot[2],
                    "Status": slot[3],
                })
        else:
            st.info("No booking slots found.")

with tab3:
        owners = parse_pipe_file(OWNERS_FILE, min_parts=3)
        pets = parse_pipe_file(PETS_FILE, min_parts=4)
        services = parse_pipe_file(SERVICES_FILE, min_parts=4)

        phone = st.text_input("Enter your phone number")

        matched_owner = None
        if phone:
            for o in owners:
                if o[2].strip() == phone.strip():
                    matched_owner = o
                    break

        if matched_owner:
            st.success(f"Welcome, {matched_owner[1]}")
            owner_id = matched_owner[0]

            owner_pets = [p for p in pets if p[1].strip() == owner_id]
            if owner_pets:
                pet_map = {f"{p[2]} ({p[3]})": p[0] for p in owner_pets}
                selected_pet_label = st.selectbox("Select Pet", list(pet_map.keys()))
                pet_id = pet_map[selected_pet_label]

                service_map = {f"{s[1]} - RM {s[2]}": s[0] for s in services}
                selected_service_label = st.selectbox("Select Service", list(service_map.keys()))
                service_id = service_map[selected_service_label]

                booking_date = st.date_input("Select Date")
                booking_time = st.text_input("Time", value="12:00")

                if st.button("Submit Booking"):
                    booking_id = generate_id(BOOKINGS_FILE, "B")
                    line = f"{booking_id}|{pet_id}|{service_id}|{booking_date}|{booking_time}|Requested"
                    append_line(BOOKINGS_FILE, line)
                    st.success(f"Booking submitted. Booking ID: {booking_id}")
            else:
                st.warning("No pets found for this owner.")
        elif phone:
            st.error("Owner not found.")

with tab4:
        phone2 = st.text_input("Enter your phone number to view booking history", key="hist_phone")
        if phone2:
            owners = parse_pipe_file(OWNERS_FILE, min_parts=3)
            pets = parse_pipe_file(PETS_FILE, min_parts=4)
            bookings = parse_pipe_file(BOOKINGS_FILE, min_parts=5)

            owner_id = None
            for o in owners:
                if o[2].strip() == phone2.strip():
                    owner_id = o[0]
                    break

            if owner_id:
                pet_ids = {p[0] for p in pets if p[1].strip() == owner_id}
                matched = [b for b in bookings if len(b) >= 2 and b[1].strip() in pet_ids]

                if matched:
                    for b in matched:
                        st.write(b)
                else:
                    st.info("No bookings found.")
            else:
                st.error("Owner not found.")

with tab5:
    phone3 = st.text_input("Enter your phone number to view payments", key="pay_phone")
    if phone3:
        owners = parse_pipe_file(OWNERS_FILE, min_parts=3)
        pets = parse_pipe_file(PETS_FILE, min_parts=4)
        bookings = parse_pipe_file(BOOKINGS_FILE, min_parts=5)
        payments = parse_pipe_file(PAYMENTS_FILE, min_parts=2)

        owner_id = None
        for o in owners:
            if o[2].strip() == phone3.strip():
                owner_id = o[0]
                break

        if owner_id:
            pet_ids = {p[0] for p in pets if p[1].strip() == owner_id}
            booking_ids = {b[0] for b in bookings if len(b) >= 2 and b[1].strip() in pet_ids}

            matched_payments = [p for p in payments if len(p) >= 2 and p[1].strip() in booking_ids]

            if matched_payments:
                for p in matched_payments:
                    st.write(p)
            else:
                st.info("No payment records found.")
        else:
            st.error("Owner not found.")

    elif role == "Booking Officer":
        st.header("Booking Officer")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Register Owner",
        "Register Pet",
        "Create Booking",
        "Cancel Booking",
        "Reschedule Booking",
        "View Bookings",
    ])

with tab1:
    name = st.text_input("Owner Name")
    phone = st.text_input("Phone Number")

    if st.button("Register Owner"):
        owner_id = generate_id(OWNERS_FILE, "")
        owner_id = str(int(owner_id)).zfill(4) if owner_id.isdigit() else owner_id
        append_line(OWNERS_FILE, f"{owner_id}|{name}|{phone}")
        st.success(f"Owner registered with ID: {owner_id}")

def generate_numeric_owner_id(path):
    rows = read_lines(path)
    max_num = 0
    for line in rows:
        first = line.split("|")[0].strip()
        if first.isdigit():
            max_num = max(max_num, int(first))
    return str(max_num + 1).zfill(4)

with tab2:
    owners = parse_pipe_file(OWNERS_FILE, min_parts=3)
    if owners:
            owner_map = {f"{o[1]} ({o[2]})": o[0] for o in owners}
            owner_label = st.selectbox("Select Owner", list(owner_map.keys()))
            owner_id = owner_map[owner_label]

            pet_name = st.text_input("Pet Name")
            pet_type = st.text_input("Pet Type")

            if st.button("Register Pet"):
                pet_id = generate_id(PETS_FILE, "P")
                append_line(PETS_FILE, f"{pet_id}|{owner_id}|{pet_name}|{pet_type}")
                st.success(f"Pet registered with ID: {pet_id}")

with tab6:
    bookings = read_lines(BOOKINGS_FILE)
    if bookings:
        for b in bookings:
            st.write(b)
    else:
        st.info("No bookings found.")



