# SPI Master and Slave Simulation

class SPISlave:

    def receive(self, data):

        print("\nSlave Received :", data)

        response = data.upper()

        return response


class SPIMaster:

    def __init__(self):

        self.slave = SPISlave()

    def transmit(self):

        message = input("Master Send Data : ")

        print("\nClock Signal Generated")

        print("Chip Select : LOW")

        print("MOSI :", message)

        response = self.slave.receive(message)

        print("MISO :", response)

        print("Chip Select : HIGH")


master = SPIMaster()

master.transmit()