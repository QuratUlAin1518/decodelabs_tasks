"""
DecodeLabs - Python Programming Industrial Training Kit
Project 2: The Expense Tracker
---------------------------------------------------------
Goal:
    Create a script where users enter expense amounts
    (e.g., 100, 50, 20). The program adds them up and
    displays the Total Spent.

Key Skill:
    Math operations & the Accumulator Pattern
    (total = total + new_expense).

Architecture (as taught in the kit):
    - INITIALIZATION (Memory): total = 0, started OUTSIDE the loop
      so state isn't wiped on every iteration ("Anatomy of State").
    - THE GATEKEEPER: raw input is a string ("100"); it must be
      transformed with int()/float() before it can be summed, or
      you get '100' + '50' = '10050' instead of 150 (Truth vs
      Disaster).
    - DEFENSIVE CODING (Digital Poka-Yoke): invalid input (like
      the word "ten") is caught with try/except ValueError instead
      of crashing the program.
    - THE LOGIC SKELETON: a continuous while True: loop acts as
      the "audit loop", accepting one transaction at a time.
    - THE KILL SWITCH: typing the sentinel value 'quit' breaks the
      loop gracefully and moves to Output.
    - PHASE 3 OUTPUT: the final total is decoupled from the
      calculation logic and handed off to a display function
      (Model -> View).
"""


def get_expense_input():
    """INPUT: The Gate. Prompt the user for one transaction.
    Returns the raw string exactly as typed (unvalidated)."""
    return input("Enter an expense amount (or type 'quit' to finish): ").strip()


def process_expense(raw_value):
    """PHASE 1: The Gatekeeper + Defensive Coding.
    Converts raw string input into a float.
    Returns (is_valid, amount)."""
    try:
        amount = float(raw_value)
        if amount < 0:
            print("⚠️  Expenses can't be negative. Try again.")
            return False, 0
        return True, amount
    except ValueError:
        print("⚠️  Invalid Data. Please enter a number (e.g., 100, 50.5).")
        return False, 0


def display_total(total):
    """PHASE 3: Output. Decoupled from the calculation logic (View)."""
    print("\n" + "=" * 30)
    print(f"💰 FINAL TOTAL SPENT: {total:.2f}")
    print("=" * 30 + "\n")


def track_expenses():
    """THE LOGIC SKELETON: The Continuous Audit loop.
    Accumulator pattern: total starts at 0 OUTSIDE the loop so
    the value survives every iteration (state, not amnesia)."""
    total = 0.0          # Initialization (Memory)
    count = 0            # bonus: track how many expenses were logged
    sentinel = "quit"    # The Kill Switch

    print("=" * 30)
    print("   DECODELABS EXPENSE TRACKER")
    print("=" * 30)

    while True:
        raw_value = get_expense_input()

        # The Kill Switch: sentinel value breaks the loop
        if raw_value.lower() == sentinel:
            break

        is_valid, amount = process_expense(raw_value)
        if is_valid:
            total += amount  # The Accumulator Pattern: State(new) = State(old) + Input
            count += 1
            print(f"✅ Added {amount:.2f} | Running total: {total:.2f}\n")

    display_total(total)
    if count > 0:
        print(f"📊 You logged {count} expense(s), averaging {total / count:.2f} each.\n")
    else:
        print("No expenses were logged.\n")


if __name__ == "__main__":
    track_expenses()
