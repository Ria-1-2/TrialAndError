def power_calculator():
    print("\n=== ELECTRICAL POWER CALCULATOR ===")
    print("1. Voltage and Current")
    print("2. Current and Resistance")
    print("3. Voltage and Resistance")

    choice = input("Choose an option: ")

    if choice == "1":
        voltage = float(input("Enter voltage (V): "))
        current = float(input("Enter current (A): "))
        power = voltage * current

    elif choice == "2":
        current = float(input("Enter current (A): "))
        resistance = float(input("Enter resistance (Ohms): "))
        power = current ** 2 * resistance

    elif choice == "3":
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohms): "))

        if resistance <= 0:
            print("Resistance must be positive.")
            return

        power = voltage ** 2 / resistance

    else:
        print("Invalid choice!")
        return

    print("Electrical Power:", power, "Watts")
