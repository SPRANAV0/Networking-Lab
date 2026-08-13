import csv
from datetime import datetime

log_file = "spi_log.csv"

with open(log_file, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Packet No",
        "Clock",
        "Chip Select",
        "MOSI",
        "MISO",
        "Status"
    ])

    packet = 1

    while True:

        message = input("\nEnter MOSI Data (type exit to stop): ")

        if message.lower() == "exit":
            break

        miso = message.upper()

        writer.writerow([
            datetime.now(),
            packet,
            "Generated",
            "LOW",
            message,
            miso,
            "PASS"
        ])

        print("\nTransmission Successful")

        print("MOSI :", message)

        print("MISO :", miso)

        packet += 1

print("\nProtocol Log Saved Successfully")

print("File :", log_file)