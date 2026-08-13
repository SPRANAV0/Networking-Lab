# SPI Multi-Slave Communication

class EEPROM:

    def communicate(self):
        print("\nEEPROM Selected")
        print("Reading Memory...")
        print("Data = 100")


class TemperatureSensor:

    def communicate(self):
        print("\nTemperature Sensor Selected")
        print("Temperature = 30 °C")


class ADC:

    def communicate(self):
        print("\nADC Selected")
        print("Analog Value = 512")


eeprom = EEPROM()
temperature = TemperatureSensor()
adc = ADC()

while True:

    print("\n========== SPI Multi-Slave ==========")

    print("1. EEPROM")

    print("2. Temperature Sensor")

    print("3. ADC")

    print("4. Exit")

    choice = input("Select Slave Device : ")

    if choice == "1":

        print("Chip Select -> EEPROM LOW")

        eeprom.communicate()

        print("Chip Select -> EEPROM HIGH")

    elif choice == "2":

        print("Chip Select -> Temperature Sensor LOW")

        temperature.communicate()

        print("Chip Select -> Temperature Sensor HIGH")

    elif choice == "3":

        print("Chip Select -> ADC LOW")

        adc.communicate()

        print("Chip Select -> ADC HIGH")

    elif choice == "4":

        print("Program Ended")

        break

    else:

        print("Invalid Choice")