import random
import time


# -----------------------------
# UART Transmitter
# -----------------------------
def transmitter(char):
    binary = format(ord(char), '08b')
    data_bits = binary[::-1]

    ones = data_bits.count("1")
    parity = "0" if ones % 2 == 0 else "1"

    frame = "0" + data_bits + parity + "1"

    return frame


# -----------------------------
# Communication Channel
# -----------------------------
def channel(frame):

    print("\nSending Frame :", frame)

    time.sleep(1)

    error = input("Inject Bit Error? (y/n): ").lower()

    if error == "y":

        position = random.randint(0, len(frame)-1)

        bit = "1" if frame[position] == "0" else "0"

        frame = frame[:position] + bit + frame[position+1:]

        print("Bit Error Injected at Position:", position)

    return frame


# -----------------------------
# Receiver
# -----------------------------
def receiver(frame):

    print("\nReceived Frame :", frame)

    if frame[0] != "0":
        print("Invalid Start Bit")
        return

    if frame[-1] != "1":
        print("Invalid Stop Bit")
        return

    data = frame[1:9]

    binary = data[::-1]

    parity = frame[9]

    ones = binary.count("1")

    expected = "0" if ones % 2 == 0 else "1"

    if parity != expected:
        print("Parity Error")
        return

    print("Received Character :", chr(int(binary, 2)))

    print("Communication Successful")


# -----------------------------
# Main Program
# -----------------------------

message = input("Enter Message : ")

for ch in message:

    frame = transmitter(ch)

    frame = channel(frame)

    receiver(frame)