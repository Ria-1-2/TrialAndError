def resistor_code():
    print("\n=== RESISTOR COLOR IDENTIFIER ===")

    DIGITS = ["black", "brown", "red", "orange", "yellow",
              "green", "blue", "violet", "gray", "white"]

    TOLERANCE = {
        "brown": 1,
        "red": 2,
        "green": 0.5,
        "blue": 0.25,
        "violet": 0.1,
        "gray": 0.05,
        "gold": 5,
        "silver": 10
    }

    def get_color(prompt, allowed):
        color = input(prompt).strip().lower()

        while color not in allowed:
            print("Invalid color!")
            print("Allowed colors:", ", ".join(allowed))
            color = input(prompt).strip().lower()

        return color

    bands = input("Number of bands (4 or 5): ").strip()

    while bands not in ["4", "5"]:
        bands = input("Invalid input. Enter 4 or 5: ").strip()

    # GET DIGIT BANDS
    value = 0

    for n in range(1, int(bands) - 1):
        allowed = DIGITS[1:] if n == 1 else DIGITS

        color = get_color(f"Band {n} color: ", allowed)

        value = value * 10 + DIGITS.index(color)

    # GET MULTIPLIER
    multipliers = DIGITS + ["gold", "silver"]

    color = get_color("Multiplier color: ", multipliers)

    if color == "gold":
        ohms = value / 10

    elif color == "silver":
        ohms = value / 100

    else:
        ohms = value * 10 ** DIGITS.index(color)

    # GET TOLERANCE
    tolerance_color = get_color(
        "Tolerance color: ",
        list(TOLERANCE)
    )

    tolerance = TOLERANCE[tolerance_color]

    # DISPLAY RESULTS
    print("\n========== RESULTS ==========")

    print(f"Resistance = {ohms:.6g} ohms")
    print(f"Tolerance = +/-{tolerance}%")

    if ohms >= 1_000_000:

        print(
            f"Conversion: {ohms:.0f} ohms / 1,000,000 "
            f"= {ohms / 1_000_000:.6g} Mohms"
        )

    elif ohms >= 1000:

        print(
            f"Conversion: {ohms:.0f} ohms / 1,000 "
            f"= {ohms / 1000:.6g} kohms"
        )

    print("=============================")