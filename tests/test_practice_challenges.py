"""Tests for 03_practice_challenges.py  (normal + boundary + invalid for every challenge)."""
import pytest

from helpers import load_module

pc = load_module("03_practice_challenges.py")


# ============================== FUNCTIONS ==============================
# F1 rectangle_area
def test_rectangle_area_normal():
    assert pc.rectangle_area(8, 5) == 40
    assert pc.rectangle_area(2.5, 4) == pytest.approx(10.0)


def test_rectangle_area_boundary():
    assert pc.rectangle_area(0, 5) == 0
    assert pc.rectangle_area(0, 0) == 0
    assert pc.rectangle_area(1, 1) == 1


@pytest.mark.parametrize("length, width", [(-1, 5), (5, -1), (-2, -2)])
def test_rectangle_area_invalid_values(length, width):
    with pytest.raises(ValueError):
        pc.rectangle_area(length, width)


@pytest.mark.parametrize("length, width", [("8", 5), (8, None), (True, 5), ([1], 2)])
def test_rectangle_area_invalid_types(length, width):
    with pytest.raises(TypeError):
        pc.rectangle_area(length, width)


# F2 percentage_out_of_1100
@pytest.mark.parametrize("marks, expected", [(950, 86.3636363636), (550, 50.0), (880, 80.0)])
def test_percentage_out_of_1100_normal(marks, expected):
    assert pc.percentage_out_of_1100(marks) == pytest.approx(expected)


@pytest.mark.parametrize("marks, expected", [(0, 0.0), (1100, 100.0), (1, 100 / 1100)])
def test_percentage_out_of_1100_boundary(marks, expected):
    assert pc.percentage_out_of_1100(marks) == pytest.approx(expected)


@pytest.mark.parametrize("marks", [-1, 1101, 5000])
def test_percentage_out_of_1100_invalid_values(marks):
    with pytest.raises(ValueError):
        pc.percentage_out_of_1100(marks)


@pytest.mark.parametrize("marks", ["950", None, True])
def test_percentage_out_of_1100_invalid_types(marks):
    with pytest.raises(TypeError):
        pc.percentage_out_of_1100(marks)


# F3 shopping_bill_with_discount
def test_shopping_bill_with_discount_normal():
    bill = pc.shopping_bill_with_discount([500, 250, 250])
    assert bill == {"subtotal": 1000, "discount": 100.0, "total": 900.0}


def test_shopping_bill_with_discount_custom_rate():
    assert pc.shopping_bill_with_discount([200], 0.5)["total"] == pytest.approx(100.0)


def test_shopping_bill_with_discount_boundary():
    assert pc.shopping_bill_with_discount([])["total"] == 0               # empty basket
    assert pc.shopping_bill_with_discount([100], 0)["total"] == 100       # 0% discount
    assert pc.shopping_bill_with_discount([100], 1)["total"] == 0         # 100% discount
    assert pc.shopping_bill_with_discount((10, 20))["subtotal"] == 30     # tuple accepted


@pytest.mark.parametrize("prices, rate", [([-1], 0.1), ([100], -0.1), ([100], 1.01)])
def test_shopping_bill_with_discount_invalid_values(prices, rate):
    with pytest.raises(ValueError):
        pc.shopping_bill_with_discount(prices, rate)


@pytest.mark.parametrize("prices, rate", [("100", 0.1), ([100, "50"], 0.1), ([100], "10%"), (None, 0.1)])
def test_shopping_bill_with_discount_invalid_types(prices, rate):
    with pytest.raises(TypeError):
        pc.shopping_bill_with_discount(prices, rate)


# F4 summarize_expenses (*args)
def test_summarize_expenses_normal():
    result = pc.summarize_expenses(500, 2500, 1500, 300)
    assert result == {"count": 4, "total": 4800, "average": 1200.0, "highest": 2500}


def test_summarize_expenses_boundary():
    assert pc.summarize_expenses() == {"count": 0, "total": 0, "average": 0, "highest": 0}
    assert pc.summarize_expenses(0) == {"count": 1, "total": 0, "average": 0.0, "highest": 0}
    assert pc.summarize_expenses(75.5)["average"] == 75.5


def test_summarize_expenses_accepts_unpacked_list():
    assert pc.summarize_expenses(*[10, 20, 30])["total"] == 60


def test_summarize_expenses_invalid():
    with pytest.raises(ValueError):
        pc.summarize_expenses(10, -1)
    with pytest.raises(TypeError):
        pc.summarize_expenses(10, "20")


# F5 build_student_profile (**kwargs)
def test_build_student_profile_normal():
    profile = pc.build_student_profile(101, "Ali", city="Sahiwal", course="Python")
    assert profile == {"student_id": 101, "name": "Ali", "city": "Sahiwal", "course": "Python"}


def test_build_student_profile_boundary():
    assert pc.build_student_profile(1, "  A  ") == {"student_id": 1, "name": "A"}


@pytest.mark.parametrize("sid, name", [(0, "Ali"), (-1, "Ali"), (1.5, "Ali"), (True, "Ali"), (1, "  ")])
def test_build_student_profile_invalid_values(sid, name):
    with pytest.raises(ValueError):
        pc.build_student_profile(sid, name)


def test_build_student_profile_invalid_type_and_duplicate_keyword():
    with pytest.raises(TypeError):
        pc.build_student_profile(1, None)
    with pytest.raises(TypeError):                       # Python itself rejects a duplicate keyword
        pc.build_student_profile(1, "Ali", student_id=2)


# ============================== STRINGS ==============================
# S1 clean_full_name
@pytest.mark.parametrize("raw, expected", [
    ("   mUHAMMAD aLI   ", "Muhammad Ali"),
    ("sara   khan", "Sara Khan"),
    ("AHMED", "Ahmed"),
])
def test_clean_full_name_normal(raw, expected):
    assert pc.clean_full_name(raw) == expected


@pytest.mark.parametrize("raw, expected", [("a", "A"), ("\tali\n", "Ali"), ("a  b   c", "A B C")])
def test_clean_full_name_boundary(raw, expected):
    assert pc.clean_full_name(raw) == expected


@pytest.mark.parametrize("raw", ["", "   ", "\t\n"])
def test_clean_full_name_invalid_values(raw):
    with pytest.raises(ValueError):
        pc.clean_full_name(raw)


@pytest.mark.parametrize("raw", [None, 123, ["Ali"]])
def test_clean_full_name_invalid_types(raw):
    with pytest.raises(TypeError):
        pc.clean_full_name(raw)


# S2 to_lowercase_email
def test_to_lowercase_email_normal():
    assert pc.to_lowercase_email("  Student@Gmail.COM ") == "student@gmail.com"


@pytest.mark.parametrize("raw", ["a@b", "A@B.C", "first.last+tag@Sub.Domain.PK"])
def test_to_lowercase_email_boundary(raw):
    assert pc.to_lowercase_email(raw) == raw.lower()


@pytest.mark.parametrize("raw", ["", "no-at-sign", "@domain.com", "user@", "a@b@c.com", "a b@c.com"])
def test_to_lowercase_email_invalid_values(raw):
    with pytest.raises(ValueError):
        pc.to_lowercase_email(raw)


def test_to_lowercase_email_invalid_type():
    with pytest.raises(TypeError):
        pc.to_lowercase_email(None)


# S3 first_n_characters
def test_first_n_characters_normal():
    assert pc.first_n_characters("Programming") == "Prog"
    assert pc.first_n_characters("Programming", 6) == "Progra"


@pytest.mark.parametrize("text, count, expected", [
    ("Hi", 4, "Hi"),          # shorter than count -> whole string
    ("abcd", 4, "abcd"),      # exactly count
    ("abcd", 0, ""),          # zero characters
    ("", 4, ""),              # empty text
])
def test_first_n_characters_boundary(text, count, expected):
    assert pc.first_n_characters(text, count) == expected


@pytest.mark.parametrize("count", [-1, 2.5, True, "4"])
def test_first_n_characters_invalid_count(count):
    with pytest.raises(ValueError):
        pc.first_n_characters("abcdef", count)


def test_first_n_characters_invalid_text():
    with pytest.raises(TypeError):
        pc.first_n_characters(1234)


# S4 reverse_text
@pytest.mark.parametrize("text, expected", [("Muhammad Ali", "ilA dammahuM"), ("abc", "cba")])
def test_reverse_text_normal(text, expected):
    assert pc.reverse_text(text) == expected


@pytest.mark.parametrize("text", ["", "a", "level", "  "])
def test_reverse_text_boundary(text):
    assert pc.reverse_text(pc.reverse_text(text)) == text   # reversing twice is identity


def test_reverse_text_invalid():
    with pytest.raises(TypeError):
        pc.reverse_text(None)


# S5 format_pk_phone
@pytest.mark.parametrize("raw", ["03001234567", "0300-1234567", "923001234567", "+92 300 1234567", "00923001234567"])
def test_format_pk_phone_normal(raw):
    assert pc.format_pk_phone(raw) == "+92 300 1234567"


@pytest.mark.parametrize("raw, expected", [("03000000000", "+92 300 0000000"), (" 0345 1234567 ", "+92 345 1234567")])
def test_format_pk_phone_boundary(raw, expected):
    assert pc.format_pk_phone(raw) == expected


@pytest.mark.parametrize("raw", ["", "abc", "0300123456", "030012345678", "02001234567", "922001234567"])
def test_format_pk_phone_invalid_values(raw):
    with pytest.raises(ValueError):
        pc.format_pk_phone(raw)


def test_format_pk_phone_invalid_type():
    with pytest.raises(TypeError):
        pc.format_pk_phone(3001234567)


# ============================== LISTS ==============================
FIVE = ("ali", "ahmed", "sara", "ayesha", "hassan")


# L1 create_student_list
def test_create_student_list_normal():
    assert pc.create_student_list(*FIVE) == ["Ali", "Ahmed", "Sara", "Ayesha", "Hassan"]


def test_create_student_list_boundary_cleans_and_keeps_order():
    names = pc.create_student_list("  z ", "y", "x", "w", "v")
    assert names == ["Z", "Y", "X", "W", "V"] and len(names) == 5


@pytest.mark.parametrize("names", [(), FIVE[:4], FIVE + ("extra",), ("a", "a", "b", "c", "d"), ("a", "A", "b", "c", "d"), ("a", "b", "c", "d", " ")])
def test_create_student_list_invalid_values(names):
    with pytest.raises(ValueError):
        pc.create_student_list(*names)


def test_create_student_list_invalid_type():
    with pytest.raises(TypeError):
        pc.create_student_list("a", "b", "c", "d", None)


# L2 add / update / remove
def test_add_update_remove_normal():
    names = pc.create_student_list(*FIVE)
    names = pc.add_name(names, "fatima")
    assert names[-1] == "Fatima"
    names = pc.update_name(names, 1, "usman")
    assert names[1] == "Usman"
    names = pc.remove_name(names, "Sara")
    assert "Sara" not in names and len(names) == 5


def test_list_operations_do_not_mutate_input():
    original = ["Ali", "Sara"]
    pc.add_name(original, "Ahmed")
    pc.update_name(original, 0, "Bilal")
    pc.remove_name(original, "Ali")
    assert original == ["Ali", "Sara"]


def test_list_operations_boundary():
    assert pc.add_name([], "ali") == ["Ali"]                   # add to empty list
    assert pc.update_name(["a", "b"], 0, "x") == ["X", "b"]    # first index
    assert pc.update_name(["a", "b"], -1, "x") == ["a", "X"]   # last index (negative)
    assert pc.remove_name(["Ali"], "Ali") == []                # remove only item
    assert pc.remove_name(["Ali", "Ali"], "Ali") == ["Ali"]    # only first occurrence


def test_list_operations_invalid():
    with pytest.raises(ValueError):
        pc.add_name(["Ali"], "   ")
    with pytest.raises(IndexError):
        pc.update_name(["a", "b"], 2, "x")
    with pytest.raises(IndexError):
        pc.update_name([], 0, "x")
    with pytest.raises(TypeError):
        pc.update_name(["a"], "0", "x")
    with pytest.raises(ValueError):
        pc.remove_name(["Ali"], "Zed")


# L3 calculate_average
def test_calculate_average_normal():
    assert pc.calculate_average([85, 90, 78, 92, 88]) == pytest.approx(86.6)


@pytest.mark.parametrize("marks, expected", [([0], 0), ([100], 100), ([0, 100], 50), ([0] * 5, 0), ([100] * 5, 100)])
def test_calculate_average_boundary(marks, expected):
    assert pc.calculate_average(marks) == pytest.approx(expected)


@pytest.mark.parametrize("marks", [[], [101], [-1], [50, 200]])
def test_calculate_average_invalid_values(marks):
    with pytest.raises(ValueError):
        pc.calculate_average(marks)


def test_calculate_average_invalid_type():
    with pytest.raises(TypeError):
        pc.calculate_average([80, "90"])


# L4 marks_at_least
def test_marks_at_least_normal():
    assert pc.marks_at_least([85, 90, 78, 92, 88]) == [85, 90, 92, 88]


@pytest.mark.parametrize("marks, threshold, expected", [
    ([80], 80, [80]), ([79], 80, []), ([], 80, []), ([100, 0], 0, [100, 0]), ([70, 90], 90, [90]),
])
def test_marks_at_least_boundary(marks, threshold, expected):
    assert pc.marks_at_least(marks, threshold) == expected


def test_marks_at_least_invalid():
    with pytest.raises(TypeError):
        pc.marks_at_least([80, "90"])
    with pytest.raises(TypeError):
        pc.marks_at_least([80], "80")


# ============================== TUPLES ==============================
STUDENT = ("Ali", 21, "Sahiwal", "Computer Science")


# T1 create_student_tuple
def test_create_student_tuple_normal():
    record = pc.create_student_tuple("Ali", 21, "Sahiwal", "Computer Science")
    assert record == STUDENT and isinstance(record, tuple)


@pytest.mark.parametrize("age", [5, 100])
def test_create_student_tuple_boundary_ages(age):
    assert pc.create_student_tuple("Ali", age, "Sahiwal", "CS")[1] == age


@pytest.mark.parametrize("args", [
    ("", 21, "Sahiwal", "CS"), ("Ali", 4, "Sahiwal", "CS"), ("Ali", 101, "Sahiwal", "CS"),
    ("Ali", 21, " ", "CS"), ("Ali", 21, "Sahiwal", ""), ("Ali", 21.5, "Sahiwal", "CS"), ("Ali", True, "Sahiwal", "CS"),
])
def test_create_student_tuple_invalid_values(args):
    with pytest.raises(ValueError):
        pc.create_student_tuple(*args)


def test_create_student_tuple_invalid_type():
    with pytest.raises(TypeError):
        pc.create_student_tuple(None, 21, "Sahiwal", "CS")


# T2 get_tuple_value
def test_get_tuple_value_normal():
    assert pc.get_tuple_value(STUDENT, 0) == "Ali"
    assert pc.get_tuple_value(STUDENT, 2) == "Sahiwal"


def test_get_tuple_value_boundary():
    assert pc.get_tuple_value(STUDENT, -1) == "Computer Science"   # last
    assert pc.get_tuple_value(STUDENT, 3) == "Computer Science"    # last positive index
    assert pc.get_tuple_value(STUDENT, -4) == "Ali"                # first via negative


@pytest.mark.parametrize("index", [4, -5, 100])
def test_get_tuple_value_invalid_index(index):
    with pytest.raises(IndexError):
        pc.get_tuple_value(STUDENT, index)


def test_get_tuple_value_invalid_types():
    with pytest.raises(TypeError):
        pc.get_tuple_value(list(STUDENT), 0)
    with pytest.raises(TypeError):
        pc.get_tuple_value(STUDENT, "0")


# T3 unpack_student
def test_unpack_student_normal():
    assert pc.unpack_student(STUDENT) == {"name": "Ali", "age": 21, "city": "Sahiwal", "course": "Computer Science"}


def test_unpack_student_boundary_empty_values_allowed_by_unpacking():
    assert pc.unpack_student(("", 0, "", ""))["age"] == 0


@pytest.mark.parametrize("record", [(), ("Ali",), ("a", 1, "c"), ("a", 1, "c", "d", "e")])
def test_unpack_student_invalid_length(record):
    with pytest.raises(ValueError):
        pc.unpack_student(record)


def test_unpack_student_invalid_type():
    with pytest.raises(TypeError):
        pc.unpack_student(list(STUDENT))


# T4 try_modify_tuple
def test_try_modify_tuple_normal():
    assert "does not support item assignment" in pc.try_modify_tuple(STUDENT)


def test_try_modify_tuple_boundary_single_item_and_original_unchanged():
    single = ("Python",)
    assert "tuple" in pc.try_modify_tuple(single)
    assert single == ("Python",)


def test_try_modify_tuple_invalid():
    with pytest.raises(ValueError):
        pc.try_modify_tuple(())
    with pytest.raises(TypeError):
        pc.try_modify_tuple(["a"])


# T5 add_student_record
def test_add_student_record_normal():
    records = pc.add_student_record([("Ali", 850, "Sahiwal")], "Sara", 920, "Lahore")
    assert records == [("Ali", 850, "Sahiwal"), ("Sara", 920, "Lahore")]
    assert all(isinstance(record, tuple) for record in records)


def test_add_student_record_boundary():
    assert pc.add_student_record([], "Ali", 0, "X") == [("Ali", 0, "X")]
    assert pc.add_student_record([], "Ali", 1100, "X")[0][1] == 1100
    original = [("Ali", 1, "X")]
    pc.add_student_record(original, "Sara", 2, "Y")
    assert original == [("Ali", 1, "X")]                 # input list untouched


@pytest.mark.parametrize("name, marks, city", [
    ("", 500, "X"), ("Ali", -1, "X"), ("Ali", 1101, "X"), ("Ali", 500, ""), ("Ali", 500.5, "X"), ("Ali", True, "X"),
])
def test_add_student_record_invalid_values(name, marks, city):
    with pytest.raises(ValueError):
        pc.add_student_record([], name, marks, city)


def test_add_student_record_invalid_type():
    with pytest.raises(TypeError):
        pc.add_student_record([], None, 500, "X")


# ============================== main ==============================
def test_main_runs_end_to_end(capsys):
    pc.main()
    out = capsys.readouterr().out
    assert "S5 Phone      : +92 300 1234567" in out
    assert out.rstrip().endswith("PRACTICE CHALLENGES COMPLETED")
