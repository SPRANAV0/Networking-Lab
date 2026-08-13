import csv
from datetime import datetime

# Create CSV file
with open("uart_log.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Frame No",
        "Character",
        "ASCII",
        "Binary",
        "Hex",
        "Parity",
        "Status"
    ])

    message = input("Enter Message: ")

    frame = 1

    for ch in message:

        binary = format(ord(ch), '08b')

        hexa = hex(ord(ch))

        ones = binary.count("1")

        parity = "Even" if ones % 2 == 0 else "Odd"

        writer.writerow([
            datetime.now(),
            frame,
            ch,
            ord(ch),
            binary,
            hexa,
            parity,
            "PASS"
        ])

        frame += 1

print("\nLog saved successfully.")
print("File Name : uart_log.csv")