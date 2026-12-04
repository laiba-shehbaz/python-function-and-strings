"""Tests for 01_functions_fundamentals.py  (normal + boundary + invalid)."""
import pytest

from helpers import load_module

fx = load_module("01_functions_fundamentals.py")


# ---------------------------- calculate_percentage ----------------------------
@pytest.mark.parametrize("obtained, total, expected", [
    (950, 1100, 86.3636363636),
    (550, 1100, 50.0),
    (45, 50, 90.0),
])
def test_calculate_percentage_normal(obtained, total, expected):
    assert fx.calculate_percentage(obtained, total) == pytest.approx(expected)


def test_calculate_percentage_default_total_is_1100():
    assert fx.calculate_percentage(1100) == pytest.approx(100.0)


@pytest.mark.parametrize("obtained, total, expected", [
    (0, 1100, 0.0),          # lowest legal mark
    (1100, 1100, 100.0),     # highest legal mark
    (0.5, 1100, 0.5 / 11),   # fractional mark
])
def test_calculate_percentage_boundary(obtained, total, expected):
    assert fx.calculate_percentage(obtained, total) == pytest.approx(expected)


@pytest.mark.parametrize("obtained, total", [
    (-1, 1100),        # negative marks
    (1101, 1100),      # above total
    (50, 0),           # zero total
    (50, -10),         # negative total
])
def test_calculate_percentage_invalid_values(obtained, total):
    with pytest.raises(ValueError):
        fx.calculate_percentage(obtained, total)


def test_calculate_percentage_invalid_type():
    with pytest.raises(TypeError):
        fx.calculate_percentage("950")


# ---------------------------------- get_grade ----------------------------------
@pytest.mark.parametrize("percentage, grade", [
    (95, "A-1"), (75, "A"), (65, "B"), (55, "C"), (20, "F"),
])
def test_get_grade_normal(percentage, grade):
    assert fx.get_grade(percentage) == grade


@pytest.mark.parametrize("percentage, grade", [
    (100, "A-1"), (80, "A-1"), (79.99, "A"), (70, "A"), (69.99, "B"),
    (60, "B"), (59.99, "C"), (50, "C"), (49.99, "F"), (0, "F"),
])
def test_get_grade_boundary(percentage, grade):
    assert fx.get_grade(percentage) == grade


@pytest.mark.parametrize("percentage", [-0.01, 100.01, -50, 1000])
def test_get_grade_invalid_range(percentage):
    with pytest.raises(ValueError):
        fx.get_grade(percentage)


def test_get_grade_invalid_type():
    with pytest.raises(TypeError):
        fx.get_grade("high")


# ----------------------------- calculate_total_expenses -----------------------------
def test_calculate_total_expenses_normal():
    assert fx.calculate_total_expenses(500, 2500, 1500, 300) == 4800


def test_calculate_total_expenses_boundary():
    assert fx.calculate_total_expenses() == 0          # no arguments
    assert fx.calculate_total_expenses(0) == 0         # zero expense
    assert fx.calculate_total_expenses(99.5) == 99.5   # single value


def test_calculate_total_expenses_invalid():
    with pytest.raises(ValueError):
        fx.calculate_total_expenses(100, -1)
    with pytest.raises(TypeError):
        fx.calculate_total_expenses(100, "50")


# ------------------------------ apply_canteen_discount ------------------------------
def test_apply_canteen_discount_normal():
    assert fx.apply_canteen_discount(1200) == pytest.approx(1080.0)
    assert fx.apply_canteen_discount(1200, is_student=False) == 1200


def test_apply_canteen_discount_boundary():
    assert fx.apply_canteen_discount(0) == 0
    assert fx.apply_canteen_discount(0.01) == pytest.approx(0.009)


def test_apply_canteen_discount_invalid():
    with pytest.raises(ValueError):
        fx.apply_canteen_discount(-5)
    with pytest.raises(TypeError):
        fx.apply_canteen_discount("1200")


# ------------------------------ calculate_student_bill ------------------------------
def test_calculate_student_bill_normal():
    assert fx.calculate_student_bill(250, 3) == 750


def test_calculate_student_bill_boundary():
    assert fx.calculate_student_bill(0, 10) == 0
    assert fx.calculate_student_bill(250, 0) == 0


@pytest.mark.parametrize("price, quantity", [(-1, 3), (250, -1)])
def test_calculate_student_bill_invalid_values(price, quantity):
    with pytest.raises(ValueError):
        fx.calculate_student_bill(price, quantity)


def test_calculate_student_bill_invalid_type():
    with pytest.raises(TypeError):
        fx.calculate_student_bill("250", 3)


# ------------------------ return-vs-print helpers and printers ------------------------
def test_get_student_name_returns_value():
    assert fx.get_student_name() == "Ahmed Khan"


def test_build_greeting_normal_and_default_city():
    assert fx.build_greeting("Ali") == "Welcome Ali! Greetings from Sahiwal."
    assert fx.build_greeting("Ahmed", "Lahore") == "Welcome Ahmed! Greetings from Lahore."


def test_build_greeting_boundary_trims_name():
    assert fx.build_greeting("  Ali  ") == "Welcome Ali! Greetings from Sahiwal."


@pytest.mark.parametrize("bad_name", ["", "   ", None, 42])
def test_build_greeting_invalid(bad_name):
    with pytest.raises(ValueError):
        fx.build_greeting(bad_name)


def test_greet_student_prints_and_returns_none(capsys):
    result = fx.greet_student("Ali")
    assert result is None                      # print() returns nothing
    assert capsys.readouterr().out == "Welcome Ali! Greetings from Sahiwal.\n"


def test_format_student_profile_normal():
    text = fx.format_student_profile(101, "Muhammad Ali", city="Sahiwal", favourite_course="Python")
    assert text.splitlines() == [
        "Student ID: 101", "Name: Muhammad Ali", "City: Sahiwal", "Favourite Course: Python",
    ]


def test_format_student_profile_boundary_no_extras():
    assert fx.format_student_profile(1, "A") == "Student ID: 1\nName: A"


@pytest.mark.parametrize("student_id, name", [(0, "Ali"), (-5, "Ali"), ("1", "Ali"), (True, "Ali"), (1, ""), (1, "  ")])
def test_format_student_profile_invalid(student_id, name):
    with pytest.raises(ValueError):
        fx.format_student_profile(student_id, name)


def test_register_student_prints_profile(capsys):
    fx.register_student(7, "Sara", city="Lahore")
    assert capsys.readouterr().out == "Student ID: 7\nName: Sara\nCity: Lahore\n"


def test_format_student_bill_normal_and_boundary():
    assert fx.format_student_bill("Ahmed Khan", 750) == "Student: Ahmed Khan\nTotal Bill: PKR 750.00"
    assert fx.format_student_bill("Ali", 0) == "Student: Ali\nTotal Bill: PKR 0.00"
    assert fx.format_student_bill("Ali", 1234567.5).endswith("PKR 1,234,567.50")


def test_format_student_bill_invalid():
    with pytest.raises(ValueError):
        fx.format_student_bill("Ali", -1)


def test_display_student_bill_prints(capsys):
    fx.display_student_bill("Ali", 100)
    assert capsys.readouterr().out == "Student: Ali\nTotal Bill: PKR 100.00\n"


def test_show_campus_information_uses_global_and_local(capsys):
    fx.show_campus_information()
    out = capsys.readouterr().out
    assert "Campus: Sahiwal Campus" in out and "Classroom: Python Lab" in out


def test_local_variable_is_not_visible_outside_function():
    assert not hasattr(fx, "classroom")        # local scope stays local
    assert fx.campus_name == "Sahiwal Campus"  # global scope is module-wide


def test_print_banner_prints_three_framed_lines(capsys):
    fx.print_banner()
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 4 and lines[0] == lines[-1] == "=" * 55


def test_main_runs_end_to_end(capsys):
    fx.main()
    out = capsys.readouterr().out
    assert "Percentage: 86.36%" in out and out.rstrip().endswith("FUNCTIONS LECTURE COMPLETED")
