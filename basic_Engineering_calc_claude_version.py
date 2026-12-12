def get_float(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


# Pure calculation functions: values in, result out
def calc_voltage(current, resistance):
    return current * resistance

def calc_current(voltage, resistance):
    if resistance == 0:
        raise ValueError("Resistance cannot be zero")
    return voltage / resistance

def calc_resistance(voltage, current):
    if current == 0:
        raise ValueError("Current cannot be zero")
    return voltage / current

def calc_power(voltage, current):
    return voltage * current

def calc_area(length, breadth):
    return length * breadth


def main():
    choice = ""
    while choice not in ("V", "I", "R", "P", "A"):
        choice = input(
            "Solve for: V(oltage), I(current), R(esistance), P(ower), A(rea): "
        ).strip().upper()

    try:
        match choice:
            case "V":
                result = calc_voltage(get_float("Current: "), get_float("Resistance: "))
                print(f"Voltage: {result:.2f} V")
            case "I":
                result = calc_current(get_float("Voltage: "), get_float("Resistance: "))
                print(f"Current: {result:.2f} A")
            case "R":
                result = calc_resistance(get_float("Voltage: "), get_float("Current: "))
                print(f"Resistance: {result:.2f} Ω")
            case "P":
                result = calc_power(get_float("Voltage: "), get_float("Current: "))
                print(f"Power: {result:.2f} W")
            case "A":
                result = calc_area(get_float("Length: "), get_float("Breadth: "))
                print(f"Area: {result:.2f}")
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()