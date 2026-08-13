# SPI EEPROM Simulation

memory = [0] * 256

status = "READY"


def write():

    address = int(input("Enter Address (0-255): "))

    data = int(input("Enter Data (0-255): "))

    if 0 <= address < 256:

        memory[address] = data

        print("Write Successful")

    else:

        print("Invalid Address")


def read():

    address = int(input("Enter Address (0-255): "))

    if 0 <= address < 256:

        print("Data =", memory[address])

    else:

        print("Invalid Address")


def erase():

    global memory

    memory = [0] * 256

    print("Memory Erased")


def status_register():

    print("Status Register :", status)


def reset():

    global memory

    memory = [0] * 256

    print("Device Reset Completed")


while True:

    print("\n===== SPI EEPROM =====")

    print("1. Write")

    print("2. Read")

    print("3. Erase")

    print("4. Status Register")

    print("5. Device Reset")

    print("6. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        write()

    elif choice == "2":

        read()

    elif choice == "3":

        erase()

    elif choice == "4":

        status_register()

    elif choice == "5":

        reset()

    elif choice == "6":

        print("Program Ended")

        break

    else:

        print("Invalid Choice")