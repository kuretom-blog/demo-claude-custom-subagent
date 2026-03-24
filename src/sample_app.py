"""
サブエージェントのデモ検証用サンプルアプリケーション

意図的に改善余地のあるコードを含んでいます。
code-improvement-scanner エージェントでの検証に使用してください。
"""

import json
import time
from typing import Any


# --- ユーザー管理 ---

users_db = {}  # 辞書に変更：O(1)検索を実現


def add_user(name, age, email):
    """ユーザーを追加する"""
    if email in users_db:
        return False
    users_db[email] = {"name": name, "age": age, "email": email, "created_at": time.time()}
    return True


def find_user(email):
    """メールアドレスでユーザーを検索する"""
    return users_db.get(email)


def get_all_users():
    """全ユーザーを取得する"""
    return list(users_db.values())


def delete_user(email):
    """ユーザーを削除する"""
    users_db.pop(email, None)


# --- データ処理 ---

def calculate_stats(numbers):
    """数値リストの統計情報を計算する（改善余地あり）"""
    if len(numbers) == 0:
        return None

    total = 0
    for n in numbers:
        total = total + n
    average = total / len(numbers)

    sorted_nums = sorted(numbers)
    if len(sorted_nums) % 2 == 0:
        median = (sorted_nums[len(sorted_nums) // 2 - 1] + sorted_nums[len(sorted_nums) // 2]) / 2
    else:
        median = sorted_nums[len(sorted_nums) // 2]

    min_val = sorted_nums[0]
    max_val = sorted_nums[-1]

    variance = 0
    for n in numbers:
        variance = variance + (n - average) ** 2
    variance = variance / len(numbers)

    return {
        "count": len(numbers),
        "sum": total,
        "average": average,
        "median": median,
        "min": min_val,
        "max": max_val,
        "variance": variance,
    }


def find_duplicates(lst):
    """リスト内の重複要素を見つける"""
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)


def flatten_dict(d, parent_key="", sep="."):
    """ネストされた辞書をフラットにする"""
    items = []
    for k, v in d.items():
        new_key = parent_key + sep + k if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


# --- テキスト処理 ---

def count_words(text):
    """テキスト内の単語数をカウントする"""
    if not text:
        return 0
    return len([w for w in text.split(" ") if w])


def is_palindrome(s):
    """回文かどうか判定する"""
    s = s.lower()
    cleaned = "".join(c for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


ALPHABET_SIZE = 26


def caesar_cipher(text, shift):
    """シーザー暗号で暗号化する"""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % ALPHABET_SIZE + base))
        else:
            result.append(char)
    return "".join(result)


# --- ファイル操作ユーティリティ ---

def read_json_file(filepath):
    """JSONファイルを読み込む"""
    with open(filepath, "r") as f:
        return json.load(f)


def write_json_file(filepath, data):
    """JSONファイルに書き込む"""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# --- FizzBuzz（面接でよくある例題） ---

def fizzbuzz(n):
    """1からnまでのFizzBuzz結果をリストで返す"""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:  # 3と5の最小公倍数でチェック
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


if __name__ == "__main__":
    # デモ実行
    add_user("Alice", 30, "alice@example.com")
    add_user("Bob", 25, "bob@example.com")
    print("Users:", get_all_users())

    stats = calculate_stats([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print("Stats:", stats)

    dupes = find_duplicates([1, 2, 3, 2, 4, 5, 3, 6])
    print("Duplicates:", dupes)

    print("Word count:", count_words("hello world  this is  a test"))
    print("Palindrome:", is_palindrome("A man a plan a canal Panama"))
    print("Caesar:", caesar_cipher("Hello World", 3))
    print("FizzBuzz:", fizzbuzz(15))
