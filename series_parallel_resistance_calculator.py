def resistance_calculator():
    print("\n=== RESISTANCE CALCULATOR ===")
    print("1. Series")
    print("2. Parallel")

    choice = input("Choose an option: ")

    r1 = float(input("Enter first resistance (Ohms): "))
    r2 = float(input("Enter second resistance (Ohms): "))

    if r1 <= 0 or r2 <= 0:
        print("Resistance must be positive.")

    elif choice == "1":
        total = r1 + r2
        print("Total Series Resistance:", total, "Ohms")

    elif choice == "2":
        total = (r1 * r2) / (r1 + r2)
        print("Total Parallel Resistance:", total, "Ohms")

    else:
        print("Invalid choice!")