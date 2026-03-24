"""sample_app のテスト"""

import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sample_app import (
    add_user,
    find_user,
    get_all_users,
    delete_user,
    calculate_stats,
    find_duplicates,
    flatten_dict,
    count_words,
    is_palindrome,
    caesar_cipher,
    fizzbuzz,
    users_db,
)


@pytest.fixture(autouse=True)
def clear_users():
    """各テスト前にユーザーDBをクリアする"""
    users_db.clear()
    yield
    users_db.clear()


class TestUserManagement:
    def test_add_user(self):
        assert add_user("Alice", 30, "alice@example.com") is True
        assert len(get_all_users()) == 1

    def test_add_duplicate_user(self):
        add_user("Alice", 30, "alice@example.com")
        assert add_user("Alice2", 25, "alice@example.com") is False

    def test_find_user(self):
        add_user("Bob", 25, "bob@example.com")
        user = find_user("bob@example.com")
        assert user is not None
        assert user["name"] == "Bob"

    def test_find_user_not_found(self):
        assert find_user("nobody@example.com") is None

    def test_delete_user(self):
        add_user("Alice", 30, "alice@example.com")
        delete_user("alice@example.com")
        assert len(get_all_users()) == 0


class TestCalculateStats:
    def test_basic_stats(self):
        result = calculate_stats([1, 2, 3, 4, 5])
        assert result["count"] == 5
        assert result["sum"] == 15
        assert result["average"] == 3.0
        assert result["median"] == 3
        assert result["min"] == 1
        assert result["max"] == 5

    def test_even_count_median(self):
        result = calculate_stats([1, 2, 3, 4])
        assert result["median"] == 2.5

    def test_empty_list(self):
        assert calculate_stats([]) is None

    def test_single_element(self):
        result = calculate_stats([42])
        assert result["average"] == 42
        assert result["median"] == 42


class TestFindDuplicates:
    def test_with_duplicates(self):
        assert sorted(find_duplicates([1, 2, 3, 2, 4, 3])) == [2, 3]

    def test_no_duplicates(self):
        assert find_duplicates([1, 2, 3]) == []

    def test_empty_list(self):
        assert find_duplicates([]) == []


class TestFlattenDict:
    def test_nested_dict(self):
        result = flatten_dict({"a": {"b": 1, "c": {"d": 2}}, "e": 3})
        assert result == {"a.b": 1, "a.c.d": 2, "e": 3}

    def test_flat_dict(self):
        result = flatten_dict({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}


class TestTextProcessing:
    def test_count_words(self):
        assert count_words("hello world") == 2

    def test_count_words_extra_spaces(self):
        assert count_words("hello  world") == 2

    def test_count_words_empty(self):
        assert count_words("") == 0

    def test_count_words_none(self):
        assert count_words(None) == 0

    def test_is_palindrome(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("hello") is False
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_caesar_cipher(self):
        assert caesar_cipher("ABC", 3) == "DEF"
        assert caesar_cipher("xyz", 3) == "abc"
        assert caesar_cipher("Hello!", 1) == "Ifmmp!"

    def test_caesar_cipher_wrap(self):
        assert caesar_cipher("Z", 1) == "A"


class TestFizzBuzz:
    def test_fizzbuzz_15(self):
        result = fizzbuzz(15)
        assert result[0] == "1"
        assert result[2] == "Fizz"
        assert result[4] == "Buzz"
        assert result[14] == "FizzBuzz"

    def test_fizzbuzz_1(self):
        assert fizzbuzz(1) == ["1"]
