# I2C Multi-Device Bus Simulation

devices = {
    10: ("EEPROM", "Memory Data = 120"),
    20: ("Temperature Sensor", "Temperature = 29°C"),
    30: ("RTC", "Time = 10:45:30"),
    40: ("Display Controller", "Display Updated")
}

while True:

    print("\n========== I2C Multi-Device Bus ==========")

    print("10 -> EEPROM")
    print("20 -> Temperature Sensor")
    print("30 -> RTC")
    print("40 -> Display Controller")
    print("50 -> Exit")

    address = int(input("\nEnter Device Address : "))

    if address == 50:
        print("Program Ended")
        break

    print("\nSTART Condition")

    if address in devices:

        name, response = devices[address]

        print("Device Selected :", name)

        print("ACK Received")

        print(response)

    else:

        print("NACK")

        print("Invalid Device Address")

    print("STOP Condition")