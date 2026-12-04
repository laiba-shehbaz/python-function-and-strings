"""
PSEB DEPLOY: Python, Django & AI Bootcamp
Week 2 - Class 1 | Student Practice Challenges (Functions, Strings, Lists, Tuples)

Every challenge from the README is implemented as a small, pure, testable
function (no input()/print() inside the logic). main() only demonstrates them.

Challenge map
-------------
Functions : F1 rectangle_area, F2 percentage_out_of_1100,
            F3 shopping_bill_with_discount, F4 summarize_expenses (*args),
            F5 build_student_profile (**kwargs)
Strings   : S1 clean_full_name, S2 to_lowercase_email,
            S3 first_n_characters, S4 reverse_text,
            S5 format_pk_phone (see clean_phone_number in 02_strings_lists_tuples.py)
Lists     : L1 create_student_list, L2 add_name / update_name / remove_name,
            L3 calculate_average, L4 marks_at_least
Tuples    : T1 create_student_tuple, T2 get_tuple_value, T3 unpack_student,
            T4 try_modify_tuple, T5 add_student_record
"""

TOTAL_MARKS = 1100
STUDENT_DISCOUNT_RATE = 0.10


# --------------------------------------------------------------------------
# Shared validation helpers
# --------------------------------------------------------------------------
def _require_number(value: object, label: str) -> float:
    """Return value if it is an int/float (bool rejected), else raise TypeError."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a number.")
    return value


def _require_text(value: object, label: str = "Value") -> str:
    """Return value if it is a string, else raise TypeError."""
    if not isinstance(value, str):
        raise TypeError(f"{label} must be a string.")
    return value


# --------------------------------------------------------------------------
# FUNCTIONS
# --------------------------------------------------------------------------
def rectangle_area(length: float, width: float) -> float:
    """F1: Return the area of a rectangle. Sides must be numbers >= 0."""
    _require_number(length, "Length")
    _require_number(width, "Width")
    if length < 0 or width < 0:
        raise ValueError("Length and width cannot be negative.")
    return length * width


def percentage_out_of_1100(obtained_marks: float) -> float:
    """F2: Return a student's percentage out of 1100 marks."""
    _require_number(obtained_marks, "Obtained marks")
    if not 0 <= obtained_marks <= TOTAL_MARKS:
        raise ValueError(f"Obtained marks must be between 0 and {TOTAL_MARKS}.")
    return obtained_marks / TOTAL_MARKS * 100


def shopping_bill_with_discount(
    prices: list[float], discount_rate: float = STUDENT_DISCOUNT_RATE
) -> dict[str, float]:
    """F3: Total a shopping basket and apply a discount (default 10%).

    Returns a dict with subtotal, discount and total (all in PKR).
    """
    if not isinstance(prices, (list, tuple)):
        raise TypeError("Prices must be a list or tuple of numbers.")
    for price in prices:
        _require_number(price, "Each price")
        if price < 0:
            raise ValueError("Prices cannot be negative.")
    _require_number(discount_rate, "Discount rate")
    if not 0 <= discount_rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1.")
    subtotal = sum(prices)
    discount = subtotal * discount_rate
    return {"subtotal": subtotal, "discount": discount, "total": subtotal - discount}


def summarize_expenses(*amounts: float) -> dict[str, float]:
    """F4: Accept any number of expenses (*args) and summarize them.

    Returns count, total, average, highest. With no amounts everything is 0.
    """
    for amount in amounts:
        _require_number(amount, "Each expense")
        if amount < 0:
            raise ValueError("Expense amounts cannot be negative.")
    if not amounts:
        return {"count": 0, "total": 0, "average": 0, "highest": 0}
    total = sum(amounts)
    return {
        "count": len(amounts),
        "total": total,
        "average": total / len(amounts),
        "highest": max(amounts),
    }


def build_student_profile(student_id: int, name: str, **details: object) -> dict[str, object]:
    """F5: Build a student profile dict; extra keyword details (**kwargs) are merged in."""
    if isinstance(student_id, bool) or not isinstance(student_id, int) or student_id <= 0:
        raise ValueError("Student ID must be a positive integer.")
    _require_text(name, "Name")
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    return {"student_id": student_id, "name": name.strip(), **details}


# --------------------------------------------------------------------------
# STRINGS
# --------------------------------------------------------------------------
def clean_full_name(raw_name: str) -> str:
    """S1: Remove surrounding and repeated inner spaces; return Title Case."""
    _require_text(raw_name, "Name")
    cleaned = " ".join(raw_name.split())
    if not cleaned:
        raise ValueError("Name cannot be empty.")
    return cleaned.title()


def to_lowercase_email(raw_email: str) -> str:
    """S2: Trim and lowercase an email address. Must contain exactly one '@'."""
    _require_text(raw_email, "Email")
    email = raw_email.strip().lower()
    local, separator, domain = email.partition("@")
    if not separator or not local or not domain or "@" in domain or " " in email:
        raise ValueError("Enter a valid email address.")
    return email


def first_n_characters(text: str, count: int = 4) -> str:
    """S3: Return the first `count` characters (default 4) using slicing."""
    _require_text(text, "Text")
    if isinstance(count, bool) or not isinstance(count, int) or count < 0:
        raise ValueError("Count must be a non-negative integer.")
    return text[:count]


def reverse_text(text: str) -> str:
    """S4: Reverse a string (e.g. a student's name) with slicing."""
    return _require_text(text, "Text")[::-1]


def format_pk_phone(raw_phone: str) -> str:
    """S5: Format a Pakistani mobile number as '+92 300 1234567'.

    Accepts 03001234567, 0300-1234567, 923001234567, +92 300 1234567, 0092....
    """
    digits = "".join(ch for ch in _require_text(raw_phone, "Phone") if ch.isdigit())
    if digits.startswith("0092"):
        digits = digits[2:]
    if digits.startswith("92") and len(digits) == 12:
        local = digits[2:]
    elif digits.startswith("03") and len(digits) == 11:
        local = digits[1:]
    else:
        raise ValueError("Enter a valid Pakistani mobile number.")
    if not local.startswith("3"):
        raise ValueError("Enter a valid Pakistani mobile number.")
    return f"+92 {local[:3]} {local[3:]}"


# --------------------------------------------------------------------------
# LISTS (functions return NEW lists, so the caller's list is never surprised)
# --------------------------------------------------------------------------
def create_student_list(*names: str) -> list[str]:
    """L1: Create a list of exactly five unique, non-empty student names."""
    if len(names) != 5:
        raise ValueError("Provide exactly five student names.")
    cleaned = [clean_full_name(name) for name in names]
    if len(set(cleaned)) != len(cleaned):
        raise ValueError("Student names must be unique.")
    return cleaned


def add_name(names: list[str], new_name: str) -> list[str]:
    """L2 (add): Return a copy of names with new_name appended."""
    return [*names, clean_full_name(new_name)]


def update_name(names: list[str], index: int, new_name: str) -> list[str]:
    """L2 (update): Return a copy with names[index] replaced."""
    if isinstance(index, bool) or not isinstance(index, int):
        raise TypeError("Index must be an integer.")
    if not -len(names) <= index < len(names):
        raise IndexError("Index out of range.")
    updated = list(names)
    updated[index] = clean_full_name(new_name)
    return updated


def remove_name(names: list[str], name: str) -> list[str]:
    """L2 (remove): Return a copy without the first occurrence of name."""
    if name not in names:
        raise ValueError(f"{name!r} is not in the list.")
    updated = list(names)
    updated.remove(name)
    return updated


def calculate_average(marks: list[float]) -> float:
    """L3: Average of examination marks (0-100 each); needs at least one mark."""
    if not marks:
        raise ValueError("Provide at least one mark.")
    for mark in marks:
        _require_number(mark, "Each mark")
        if not 0 <= mark <= 100:
            raise ValueError("Each mark must be between 0 and 100.")
    return sum(marks) / len(marks)


def marks_at_least(marks: list[float], threshold: float = 80) -> list[float]:
    """L4: Return marks greater than or equal to threshold, original order kept."""
    for mark in marks:
        _require_number(mark, "Each mark")
    _require_number(threshold, "Threshold")
    return [mark for mark in marks if mark >= threshold]


# --------------------------------------------------------------------------
# TUPLES
# --------------------------------------------------------------------------
def create_student_tuple(name: str, age: int, city: str, course: str) -> tuple:
    """T1: Create an immutable (name, age, city, course) record."""
    for label, value in (("Name", name), ("City", city), ("Course", course)):
        _require_text(value, label)
        if not value.strip():
            raise ValueError(f"{label} cannot be empty.")
    if isinstance(age, bool) or not isinstance(age, int) or not 5 <= age <= 100:
        raise ValueError("Age must be an integer between 5 and 100.")
    return (name.strip(), age, city.strip(), course.strip())


def get_tuple_value(record: tuple, index: int) -> object:
    """T2: Access a tuple value by index (negative indexes allowed)."""
    if not isinstance(record, tuple):
        raise TypeError("Record must be a tuple.")
    if isinstance(index, bool) or not isinstance(index, int):
        raise TypeError("Index must be an integer.")
    if not -len(record) <= index < len(record):
        raise IndexError("Index out of range.")
    return record[index]


def unpack_student(record: tuple) -> dict[str, object]:
    """T3: Unpack a 4-item student tuple into named variables, return as a dict."""
    if not isinstance(record, tuple):
        raise TypeError("Record must be a tuple.")
    name, age, city, course = record  # ValueError automatically if length != 4
    return {"name": name, "age": age, "city": city, "course": course}


def try_modify_tuple(record: tuple) -> str:
    """T4: Try to change a tuple item and return the TypeError message produced.

    Why it fails: tuples are immutable, so item assignment is not supported.
    """
    if not isinstance(record, tuple):
        raise TypeError("Record must be a tuple.")
    if not record:
        raise ValueError("Tuple is empty; there is nothing to modify.")
    try:
        record[0] = "changed"  # type: ignore[index]
    except TypeError as error:
        return str(error)
    raise AssertionError("Tuples should never be modifiable.")  # pragma: no cover


def add_student_record(
    records: list[tuple], name: str, marks: int, city: str
) -> list[tuple]:
    """T5: Return a new list of (name, marks, city) tuples with one more record."""
    _require_text(name, "Name")
    _require_text(city, "City")
    if not name.strip() or not city.strip():
        raise ValueError("Name and city cannot be empty.")
    if isinstance(marks, bool) or not isinstance(marks, int) or not 0 <= marks <= TOTAL_MARKS:
        raise ValueError(f"Marks must be an integer between 0 and {TOTAL_MARKS}.")
    return [*records, (name.strip(), marks, city.strip())]


# --------------------------------------------------------------------------
# Demonstration
# --------------------------------------------------------------------------
def main() -> None:
    """Demonstrate every challenge."""
    print("=== FUNCTIONS ===")
    print("F1 Rectangle area 8 x 5 :", rectangle_area(8, 5))
    print(f"F2 950/1100 percentage  : {percentage_out_of_1100(950):.2f}%")
    print("F3 Bill [500, 250, 250] :", shopping_bill_with_discount([500, 250, 250]))
    print("F4 Expenses             :", summarize_expenses(500, 2500, 1500, 300))
    print("F5 Profile              :", build_student_profile(101, "Ali", city="Sahiwal"))

    print("\n=== STRINGS ===")
    print("S1 Clean name :", repr(clean_full_name("   mUHAMMAD    aLI  ")))
    print("S2 Email      :", to_lowercase_email("  Student@Gmail.COM "))
    print("S3 First four :", first_n_characters("Programming"))
    print("S4 Reversed   :", reverse_text("Muhammad Ali"))
    print("S5 Phone      :", format_pk_phone("0300-1234567"))

    print("\n=== LISTS ===")
    names = create_student_list("Ali", "Ahmed", "Sara", "Ayesha", "Hassan")
    print("L1 Created :", names)
    names = add_name(names, "Fatima")
    names = update_name(names, 1, "Usman")
    names = remove_name(names, "Sara")
    print("L2 Edited  :", names)
    exam_marks = [85, 90, 78, 92, 88]
    print("L3 Average :", calculate_average(exam_marks))
    print("L4 >= 80   :", marks_at_least(exam_marks))

    print("\n=== TUPLES ===")
    student = create_student_tuple("Ali", 21, "Sahiwal", "Computer Science")
    print("T1 Created  :", student)
    print("T2 Index 2  :", get_tuple_value(student, 2))
    print("T3 Unpacked :", unpack_student(student))
    print("T4 Modify   :", try_modify_tuple(student))
    records = add_student_record([("Ali", 850, "Sahiwal")], "Sara", 920, "Lahore")
    print("T5 Records  :", records)

    print("\nPRACTICE CHALLENGES COMPLETED")


if __name__ == "__main__":
    main()
