# I2C Master and Slave Communication

class I2CSlave:

    def __init__(self, address, name):

        self.address = address

        self.name = name

    def receive(self, data):

        print("\nACK Received")

        print(self.name, "Received :", data)

        return "ACK"


slaves = {

    10: I2CSlave(10, "Temperature Sensor"),

    20: I2CSlave(20, "EEPROM"),

    30: I2CSlave(30, "Display")

}


print("Available Slave Addresses")

print("10 -> Temperature Sensor")

print("20 -> EEPROM")

print("30 -> Display")

address = int(input("\nEnter Slave Address : "))

data = input("Enter Data : ")

print("\nSTART Condition")

if address in slaves:

    print("Address Matched :", address)

    print("Write Bit : 0")

    response = slaves[address].receive(data)

    print("Master Received :", response)

else:

    print("NACK")

    print("Invalid Slave Address")

print("STOP Condition")