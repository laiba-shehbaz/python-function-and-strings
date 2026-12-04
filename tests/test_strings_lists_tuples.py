"""Tests for 02_strings_lists_tuples.py  (normal + boundary + invalid)."""
import pytest

from helpers import load_module

sl = load_module("02_strings_lists_tuples.py")


# ------------------------------- clean_user_input -------------------------------
def test_clean_user_input_normal():
    assert sl.clean_user_input("  Ali  ") == "Ali"


@pytest.mark.parametrize("raw, expected", [("", ""), ("   ", ""), ("\t\nAli\n", "Ali"), ("A  B", "A  B")])
def test_clean_user_input_boundary(raw, expected):
    assert sl.clean_user_input(raw) == expected   # inner spaces are untouched


@pytest.mark.parametrize("bad", [None, 123, ["Ali"]])
def test_clean_user_input_invalid(bad):
    with pytest.raises(TypeError):
        sl.clean_user_input(bad)


# --------------------------------- clean_email ---------------------------------
def test_clean_email_normal():
    assert sl.clean_email("  STUDENT@GMAIL.COM  ") == "student@gmail.com"


@pytest.mark.parametrize("raw, expected", [("", ""), ("a@b.c", "a@b.c"), ("MiXeD@Case.Org", "mixed@case.org")])
def test_clean_email_boundary(raw, expected):
    assert sl.clean_email(raw) == expected


@pytest.mark.parametrize("bad", [None, 5.5, b"a@b.c"])
def test_clean_email_invalid(bad):
    with pytest.raises(TypeError):
        sl.clean_email(bad)


# ------------------------------- clean_phone_number -------------------------------
@pytest.mark.parametrize("raw", [
    "03001234567", "0300-1234567", "0300 1234567", "923001234567",
    "+92 300 1234567", "+92-300-1234567", "00923001234567",
])
def test_clean_phone_number_normal(raw):
    assert sl.clean_phone_number(raw) == "+92 300 1234567"


@pytest.mark.parametrize("raw, expected", [
    ("03000000000", "+92 300 0000000"),      # all-zero subscriber part
    ("03999999999", "+92 399 9999999"),      # highest digits
    ("  0300-1234567  ", "+92 300 1234567"), # surrounding whitespace
])
def test_clean_phone_number_boundary(raw, expected):
    assert sl.clean_phone_number(raw) == expected


@pytest.mark.parametrize("raw", [
    "", "abc", "0300123456",        # too short (10 digits)
    "030012345678",                 # too long (12 digits)
    "02001234567",                  # does not start with 03
    "922001234567",                 # 92 + 2xx... : 12 digits but not a mobile prefix
    "+1 202 555 0100",              # foreign number
])
def test_clean_phone_number_invalid_values(raw):
    with pytest.raises(ValueError):
        sl.clean_phone_number(raw)


@pytest.mark.parametrize("bad", [None, 3001234567])
def test_clean_phone_number_invalid_type(bad):
    with pytest.raises(TypeError):
        sl.clean_phone_number(bad)


# ---------------------------------- parse_skills ----------------------------------
def test_parse_skills_normal():
    assert sl.parse_skills("Python, Django, HTML") == ["Python", "Django", "HTML"]


@pytest.mark.parametrize("raw, expected", [
    ("", []), ("   ", []), (",", []), ("Python", ["Python"]),
    ("a,,b", ["a", "b"]), (" a , b ,", ["a", "b"]),
])
def test_parse_skills_boundary(raw, expected):
    assert sl.parse_skills(raw) == expected


def test_parse_skills_invalid():
    with pytest.raises(TypeError):
        sl.parse_skills(None)


def test_join_skills_normal_and_boundary():
    assert sl.join_skills(["Python", "Django"]) == "Python | Django"
    assert sl.join_skills([]) == ""
    assert sl.join_skills(["Only"]) == "Only"
    assert sl.join_skills(["a", "b"], ", ") == "a, b"


def test_join_skills_invalid():
    with pytest.raises(TypeError):
        sl.join_skills(["Python", 3])


# ------------------------------- calculate_average -------------------------------
def test_calculate_average_normal():
    assert sl.calculate_average([750, 820, 900, 670, 950]) == pytest.approx(818.0)


@pytest.mark.parametrize("values, expected", [([5], 5), ([0, 0], 0), ([-2, 2], 0), ([1.5, 2.5], 2.0)])
def test_calculate_average_boundary(values, expected):
    assert sl.calculate_average(values) == pytest.approx(expected)


def test_calculate_average_invalid():
    with pytest.raises(ValueError):
        sl.calculate_average([])
    with pytest.raises(TypeError):
        sl.calculate_average(["a", "b"])


# --------------------------------- filter_at_least ---------------------------------
def test_filter_at_least_normal():
    assert sl.filter_at_least([85, 90, 78, 92, 88], 80) == [85, 90, 92, 88]


@pytest.mark.parametrize("values, threshold, expected", [
    ([80], 80, [80]),            # equal to threshold is included
    ([79.99], 80, []),           # just below
    ([], 80, []),                # empty input
    ([1, 2, 3], 0, [1, 2, 3]),   # everything passes
    ([1, 2, 3], 99, []),         # nothing passes
])
def test_filter_at_least_boundary(values, threshold, expected):
    assert sl.filter_at_least(values, threshold) == expected


def test_filter_at_least_invalid():
    with pytest.raises(TypeError):
        sl.filter_at_least(["a"], 80)


# --------------------------------- square_numbers ---------------------------------
def test_square_numbers_normal():
    assert sl.square_numbers([1, 2, 3, 4, 5, 6]) == [1, 4, 9, 16, 25, 36]


def test_square_numbers_boundary():
    assert sl.square_numbers([]) == []
    assert sl.square_numbers([0, -3, 0.5]) == [0, 9, 0.25]


def test_square_numbers_invalid():
    with pytest.raises(TypeError):
        sl.square_numbers(["2"] * 1 + [None])


# --------------------------------- format_record_row ---------------------------------
def test_format_record_row_normal():
    assert sl.format_record_row("Ali", 850, "Sahiwal") == "Name: Ali        | Marks: 850  | City: Sahiwal"


def test_format_record_row_boundary_long_name_not_truncated():
    assert "Muhammad Ali Khan" in sl.format_record_row("Muhammad Ali Khan", 1, "X")


def test_format_record_row_invalid_format_spec_for_none():
    with pytest.raises(TypeError):
        sl.format_record_row(None, 850, "Sahiwal")   # None cannot use the '<10' spec


# ------------------------------------ main() ------------------------------------
def test_main_runs_end_to_end(capsys):
    sl.main()
    out = capsys.readouterr().out
    assert "Phone: +92 300 1234567" in out
    assert "Squares: [1, 4, 9, 16, 25, 36]" in out
    assert "Marks >= 80: [85, 90, 92, 88]" in out
    assert "Average: 818.00" in out
    assert out.rstrip().endswith("STRINGS, LISTS & TUPLES LECTURE COMPLETED")


def test_string_immutability_and_tuple_immutability_concepts():
    word = "Sahiwal"
    with pytest.raises(TypeError):
        word[0] = "X"
    record = ("Ali", 21)
    with pytest.raises(TypeError):
        record[0] = "Ahmed"
