# SPI CRC Verification

def calculate_crc(data):
    crc = 0

    for ch in data:
        crc ^= ord(ch)

    return crc


def transmitter():

    message = input("Enter Message : ")

    crc = calculate_crc(message)

    print("\n----- Transmitter -----")

    print("Message :", message)

    print("CRC     :", crc)

    return message, crc


def receiver(message, received_crc):

    print("\n----- Receiver -----")

    calculated_crc = calculate_crc(message)

    print("Received CRC   :", received_crc)

    print("Calculated CRC :", calculated_crc)

    if calculated_crc == received_crc:

        print("\nPacket Accepted")

        print("Data :", message)

    else:

        print("\nCRC Error")

        print("Packet Rejected")


message, crc = transmitter()

choice = input("\nInject CRC Error? (y/n): ")

if choice.lower() == "y":

    crc += 1

receiver(message, crc)