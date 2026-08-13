# SPI Communication Modes

spi_modes = {
    0: {"CPOL": 0, "CPHA": 0},
    1: {"CPOL": 0, "CPHA": 1},
    2: {"CPOL": 1, "CPHA": 0},
    3: {"CPOL": 1, "CPHA": 1}
}

message = input("Enter Message: ")

print("\nSPI Communication Modes\n")

for mode in spi_modes:

    print("-------------------------------")

    print("SPI Mode :", mode)

    print("CPOL     :", spi_modes[mode]["CPOL"])

    print("CPHA     :", spi_modes[mode]["CPHA"])

    print("Clock    : Generated")

    print("MOSI     :", message)

    print("MISO     :", message.upper())

    print("Transmission Successful\n")