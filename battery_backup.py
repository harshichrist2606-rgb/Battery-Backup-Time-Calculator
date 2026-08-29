print("===================================")
print("     BATTERY BACKUP TIME CALCULATOR")
print("===================================")

voltage = float(input("Enter battery voltage (V): "))
capacity = float(input("Enter battery capacity (Ah): "))
load = float(input("Enter load power (W): "))
efficiency = float(input("Enter system efficiency (%): "))

if voltage <= 0 or capacity <= 0 or load <= 0:
    print("\nInvalid input!")
elif efficiency <= 0 or efficiency > 100:
    print("\nEfficiency must be between 0 and 100%.")
else:
    battery_energy = voltage * capacity
    backup_time = (battery_energy * (efficiency / 100)) / load

    hours = int(backup_time)
    minutes = int((backup_time - hours) * 60)

    print("\n========== RESULTS ==========")
    print(f"Battery Voltage = {voltage:.2f} V")
    print(f"Battery Capacity = {capacity:.2f} Ah")
    print(f"Battery Energy = {battery_energy:.2f} Wh")
    print(f"Load Power = {load:.2f} W")
    print(f"System Efficiency = {efficiency:.2f}%")
    print(f"Backup Time = {backup_time:.2f} hours")
    print(f"Backup Time = {hours} hours {minutes} minutes")
    print("==============================")
