# UART Packet-Based Communication

HEADER = "START"
END_MARKER = "END"


# -----------------------------
# Checksum Function
# -----------------------------
def checksum(data):
    total = 0

    for ch in data:
        total += ord(ch)

    return total % 256


# -----------------------------
# Transmitter
# -----------------------------
def transmitter(message):

    packet = {

        "Header": HEADER,

        "Length": len(message),

        "Payload": message,

        "Checksum": checksum(message),

        "End": END_MARKER

    }

    return packet


# -----------------------------
# Receiver
# -----------------------------
def receiver(packet):

    print("\nReceived Packet\n")

    for key, value in packet.items():
        print(key, ":", value)

    if packet["Header"] != HEADER:
        print("\nInvalid Header")
        return

    if packet["End"] != END_MARKER:
        print("\nInvalid End Marker")
        return

    if checksum(packet["Payload"]) != packet["Checksum"]:
        print("\nChecksum Error")
        return

    print("\nPacket Accepted")
    print("Message :", packet["Payload"])


# -----------------------------
# Main Program
# -----------------------------

message = input("Enter Message : ")

packet = transmitter(message)

receiver(packet)