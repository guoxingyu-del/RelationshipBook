import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from account_book import AccountBook, COLUMN_WIDTHS, get_text_width, truncate_text, pad_to_width

def test_width_calculation():
    print("测试中文字符宽度计算:")
    test_cases = [
        ("中", 2),
        ("abc", 3),
        ("中文123", 4 + 3),
        ("，。；", 6),
    ]
    for text, expected in test_cases:
        actual = get_text_width(text)
        result = "✓" if actual == expected else "✗"
        print(f"  {result} '{text}' -> 期望 {expected}, 实际 {actual}")
    print()

def test_truncate_text():
    print("测试文本截断换行:")
    
    text1 = "短文本"
    lines1 = truncate_text(text1, 20)
    print(f"  短文本 (宽度20): {lines1}")
    
    text2 = "这是一个非常长的中文文本，需要换行显示才能完整展示所有内容"
    lines2 = truncate_text(text2, 20)
    print(f"  长文本 (宽度20):")
    for i, line in enumerate(lines2):
        print(f"    第{i+1}行: '{line}' (宽度: {get_text_width(line)})")
    print()

def test_pad_to_width():
    print("测试对齐填充:")
    
    text = "测试"
    width = 10
    
    left = pad_to_width(text, width, 'left')
    center = pad_to_width(text, width, 'center')
    right = pad_to_width(text, width, 'right')
    
    print(f"  原始: '{text}' (宽度: {get_text_width(text)})")
    print(f"  左对齐: '{left}'")
    print(f"  居中对齐: '{center}'")
    print(f"  右对齐: '{right}'")
    print()

def test_display_records():
    print("测试记录显示:")
    print("=" * 70)
    
    book = AccountBook()
    
    print("\n--- 所有账单 ---")
    records = book.get_all_records()
    book.display_records(records)
    
    print("\n--- 按姓名查询 '王五' ---")
    records = book.get_records_by_name("王五")
    book.display_records(records)

if __name__ == "__main__":
    test_width_calculation()
    test_truncate_text()
    test_pad_to_width()
    test_display_records()
