from ohms_law_calculator import ohms_law
from resistor_color_code_identifier import resistor_code
from series_parallel_resistance_calculator import resistance_calculator
from electrical_power_calculator import power_calculator


while True:
    print("\n====================================")
    print("           ECE TOOLKIT")
    print("====================================")
    print("1. Ohm's Law Calculator")
    print("2. Resistor Color Code Identifier")
    print("3. Series and Parallel Resistance")
    print("4. Electrical Power Calculator")
    print("5. Done / Exit")
    print("====================================")

    choice = input("What would you like to do? ")

    if choice == "1":
        ohms_law()

    elif choice == "2":
        resistor_code()

    elif choice == "3":
        resistance_calculator()

    elif choice == "4":
        power_calculator()

    elif choice == "5":
        print("\nThank you for using ECE Toolkit!")
        print("Have a great day!")
        break

    else:
        print("\nInvalid choice! Please select from 1-5.")