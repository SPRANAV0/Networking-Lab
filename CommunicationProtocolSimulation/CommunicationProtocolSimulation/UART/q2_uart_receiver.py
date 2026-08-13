def uart_receiver(frame):
    print("Received Frame :", frame)

    # Check frame length
    if len(frame) != 11:
        print("Error: Invalid UART frame length")
        return

    # Check start bit
    if frame[0] != "0":
        print("Frame Error: Invalid Start Bit")
        return

    # Check stop bit
    if frame[-1] != "1":
        print("Frame Error: Invalid Stop Bit")
        return

    # Extract data bits
    data_bits = frame[1:9]

    # Reverse to original order
    binary = data_bits[::-1]

    # Extract parity bit
    received_parity = frame[9]

    # Calculate expected even parity
    ones = binary.count("1")
    expected_parity = "0" if ones % 2 == 0 else "1"

    if received_parity != expected_parity:
        print("Parity Error")
        return

    # Convert binary to ASCII
    character = chr(int(binary, 2))

    print("Binary Data  :", binary)
    print("ASCII Value  :", ord(character))
    print("Character    :", character)
    print("Frame Status : Valid")


frame = input("Enter UART Frame: ")

uart_receiver(frame)