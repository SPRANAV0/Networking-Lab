# I2C Register-Based Device

registers = {
    0: 25,        # Temperature
    1: 60,        # Humidity
    2: 100,       # Light
    3: 0          # Configuration
}

while True:

    print("\n===== I2C Register Device =====")

    print("1. Read Register")

    print("2. Write Register")

    print("3. Display Registers")

    print("4. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        address = int(input("Register Address : "))

        if address in registers:

            print("Value =", registers[address])

        else:

            print("Invalid Register")

    elif choice == "2":

        address = int(input("Register Address : "))

        value = int(input("New Value : "))

        if address in registers:

            registers[address] = value

            print("Register Updated Successfully")

        else:

            print("Invalid Register")

    elif choice == "3":

        print("\nCurrent Register Values")

        for key, value in registers.items():

            print("Register", key, "=", value)

    elif choice == "4":

        print("Program Ended")

        break

    else:

        print("Invalid Choice")