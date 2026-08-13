def uart_frame(char, parity="even"):
    binary = format(ord(char), '08b')

    data_bits = binary[::-1]

    ones = data_bits.count("1")

    if parity.lower() == "even":
        parity_bit = "0" if ones % 2 == 0 else "1"
    else:
        parity_bit = "1" if ones % 2 == 0 else "0"

    frame = "0" + data_bits + parity_bit + "1"

    print("\nCharacter :", char)
    print("ASCII     :", ord(char))
    print("Binary    :", binary)
    print("Data Bits :", data_bits)
    print("Parity Bit:", parity_bit)
    print("UART Frame:", frame)


text = input("Enter text: ")

for ch in text:
    uart_frame(ch)