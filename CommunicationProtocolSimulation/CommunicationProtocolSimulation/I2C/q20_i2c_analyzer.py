import csv
from datetime import datetime

with open("i2c_log.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Address",
        "Data",
        "ACK",
        "Status"
    ])

    while True:

        address = input("Device Address (exit to stop): ")

        if address.lower() == "exit":
            break

        data = input("Data : ")

        writer.writerow([
            datetime.now(),
            address,
            data,
            "ACK",
            "PASS"
        ])

print("Log Saved Successfully")