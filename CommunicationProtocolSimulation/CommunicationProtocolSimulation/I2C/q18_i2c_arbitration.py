import time

print("===== I2C Arbitration =====")

master1 = input("Master 1 wants bus? (y/n): ")
master2 = input("Master 2 wants bus? (y/n): ")

if master1 == "y" and master2 == "y":
    print("\nBoth Masters requested the bus.")
    print("Master 1 wins arbitration.")
elif master1 == "y":
    print("\nMaster 1 gets the bus.")
elif master2 == "y":
    print("\nMaster 2 gets the bus.")
else:
    print("\nNo Master requested the bus.")

print("\nClock Stretching...")

time.sleep(2)

print("Slave Released Clock")

print("Communication Completed Successfully")