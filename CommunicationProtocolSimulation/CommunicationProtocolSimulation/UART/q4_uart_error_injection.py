import random

# -------------------------------
# UART Frame Generator
# -------------------------------
def create_frame(char):

    binary = format(ord(char), '08b')

    data = binary[::-1]

    ones = data.count("1")

    parity = "0" if ones % 2 == 0 else "1"

    frame = "0" + data + parity + "1"

    return frame


# -------------------------------
# Error Injection
# -------------------------------
def inject_error(frame):

    print("\nOriginal Frame :", frame)

    print("""
1. Start Bit Error
2. Data Bit Error
3. Parity Error
4. Stop Bit Error
5. No Error
""")

    choice = input("Select Error Type: ")

    frame = list(frame)

    if choice == "1":
        frame[0] = "1"

    elif choice == "2":
        pos = random.randint(1,8)
        frame[pos] = "1" if frame[pos]=="0" else "0"

    elif choice == "3":
        frame[9] = "1" if frame[9]=="0" else "0"

    elif choice == "4":
        frame[10] = "0"

    return "".join(frame)


# -------------------------------
# Receiver
# -------------------------------
def receiver(frame):

    print("\nReceived Frame :", frame)

    if frame[0] != "0":
        print("Error : Invalid Start Bit")
        return

    if frame[10] != "1":
        print("Error : Invalid Stop Bit")
        return

    data = frame[1:9]

    binary = data[::-1]

    parity = frame[9]

    ones = binary.count("1")

    expected = "0" if ones % 2 == 0 else "1"

    if parity != expected:
        print("Error : Parity Error")
        return

    character = chr(int(binary,2))

    print("Character :", character)

    print("Frame Received Successfully")


# -------------------------------
# Main
# -------------------------------

text = input("Enter Character : ")

frame = create_frame(text[0])

frame = inject_error(frame)

receiver(frame)