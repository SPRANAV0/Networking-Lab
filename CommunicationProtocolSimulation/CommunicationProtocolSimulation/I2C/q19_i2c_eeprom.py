memory = [0] * 256

while True:

    print("\n===== I2C EEPROM =====")

    print("1. Write")
    print("2. Read")
    print("3. Memory Dump")
    print("4. Erase")
    print("5. Exit")

    choice = input("Choice : ")

    if choice == "1":

        addr = int(input("Address : "))
        data = int(input("Data : "))

        if 0 <= addr < 256:
            memory[addr] = data
            print("Write Successful")
        else:
            print("Invalid Address")

    elif choice == "2":

        addr = int(input("Address : "))

        if 0 <= addr < 256:
            print("Data =", memory[addr])
        else:
            print("Invalid Address")

    elif choice == "3":

        for i in range(20):
            print(i, ":", memory[i])

    elif choice == "4":

        memory = [0] * 256

        print("Memory Erased")

    elif choice == "5":

        print("Program Ended")

        break

    else:

        print("Invalid Choice")