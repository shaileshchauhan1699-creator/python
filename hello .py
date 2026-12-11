import math


def calculate_expression(expr: str):
    """Safely evaluates scientific math expressions with degrees for trig."""
    allowed_names = {
        k: getattr(math, k)
        for k in (
            "sqrt",
            "log10",
            "log",
            "exp",
            "pow",
            "fabs",
            "factorial",
            "pi",
            "e",
            "tau",
            "radians",
            "degrees",
        )
        if hasattr(math, k)
    }

    # Degree-based trigonometry helpers
    allowed_names["sin"] = lambda deg: round(math.sin(math.radians(deg)), 10)
    allowed_names["cos"] = lambda deg: round(math.cos(math.radians(deg)), 10)
    allowed_names["tan"] = lambda deg: round(
        math.tan(math.radians(deg)), 10
    ) if deg % 180 != 90 else (_ for _ in ()).throw(
        ValueError("tan(90) ya odd multiples of 90 undefined hote hain.")
    )
    allowed_names["abs"] = abs
    allowed_names["round"] = round

    # Support '^' as power operator just like a calculator
    cleaned_expr = expr.replace("^", "**")
    return eval(cleaned_expr, {"__builtins__": {}}, allowed_names)


def show_menu():
    print("\n" + "=" * 48)
    print("       PYTHON SCIENTIFIC CALCULATOR (VS CODE)")
    print("=" * 48)
    print("Direct expression likh kar bhi run kar sakte hain:")
    print("  Examples:  (5 + 3) * 2   |   2^4 + sqrt(81)")
    print("             sin(30) + cos(60)  |  log10(1000)")
    print("-" * 48)
    print("Supported functions:")
    print("  Basic: +, -, *, /, //, %, ^ (power)")
    print("  Roots & Power: sqrt(x), pow(x, y)")
    print("  Trigonometry (in degrees): sin(x), cos(x), tan(x)")
    print("  Logarithms: log10(x), log(x) [natural log ln]")
    print("  Other: factorial(n), abs(x), pi, e")
    print("  Command: 'help' (guide)  |  'q' (exit)")
    print("=" * 48)


def run_calculator():
    show_menu()
    while True:
        user_input = input("\nExpression ya command daalein: ").strip()

        if not user_input:
            continue

        lower_cmd = user_input.lower()
        if lower_cmd in ("q", "quit", "exit"):
            print("Calculator band ho gaya. Dhanyavaad!")
            break

        if lower_cmd == "help":
            show_menu()
            continue

        try:
            result = calculate_expression(user_input)
            print(f"Result: {result}")
        except ZeroDivisionError:
            print("Error: 0 se divide nahi ho sakta.")
        except ValueError as ve:
            print(f"Math Error: {ve}")
        except SyntaxError:
            print(
                "Syntax Error: Kripya sahi mathematical expression likhein (jaise 12 + 8 ya sqrt(16))."
            )
        except Exception as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    run_calculator()