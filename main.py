"""CLI entry point for the AI two-number calculator."""
from calculator import add
from agent import run_agent


def main():
    print("AI Two-Number Calculator")
    print("------------------------")
    first = input("Enter the first number: ").strip()
    second = input("Enter the second number: ").strip()

    try:
        a = float(first)
        b = float(second)
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("\n1) Direct calculator")
    print("2) Ask the AI agent to use the calculator tool")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        try:
            print(run_agent(a, b))
        except RuntimeError as exc:
            print("Agent could not run:", exc)
    else:
        print("Unknown choice.")


if __name__ == "__main__":
    main()
