#updated for pushing 1

import os

def safe_read_file(file_name):
    records = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    records.append(line)
    except FileNotFoundError:
        pass

    return records


def generate_id(file_name, prefix):

    if not os.path.exists(file_name):
        return prefix + "001"

    max_number = 0

    with open(file_name, "r") as file:
        for line in file:
            parts = line.strip().split("|")
            record_id = parts[0]

            if record_id.startswith(prefix):
                try:
                    number = int(record_id[1:])
                    if number > max_number:
                        max_number = number
                except:
                    continue

    new_number = str(max_number + 1).zfill(3)
    return prefix + new_number