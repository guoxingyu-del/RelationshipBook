import json
import os

DATA_FILE = "data.json"

COLUMN_WIDTHS = {
    "序号": 6,
    "姓名": 10,
    "金额": 12,
    "事由": 24,
    "日期": 16
}


def get_text_width(text):
    width = 0
    for char in text:
        if '\u4e00' <= char <= '\u9fff' or char in '，。、；：""''（）【】《》——……':
            width += 2
        else:
            width += 1
    return width


def truncate_text(text, max_width):
    if get_text_width(text) <= max_width:
        return [text]
    
    lines = []
    current_line = ""
    current_width = 0
    
    for char in text:
        char_width = 2 if ('\u4e00' <= char <= '\u9fff' or char in '，。、；：""''（）【】《》——……') else 1
        
        if current_width + char_width > max_width:
            lines.append(current_line)
            current_line = char
            current_width = char_width
        else:
            current_line += char
            current_width += char_width
    
    if current_line:
        lines.append(current_line)
    
    return lines


def pad_to_width(text, width, align='left'):
    text_width = get_text_width(text)
    padding = width - text_width
    if padding <= 0:
        return text
    
    if align == 'center':
        left_pad = padding // 2
        right_pad = padding - left_pad
        return ' ' * left_pad + text + ' ' * right_pad
    elif align == 'right':
        return ' ' * padding + text
    else:
        return text + ' ' * padding


class AccountBook:
    def __init__(self):
        self.records = self._load_data()

    def _load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def _save_data(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.records, f, ensure_ascii=False, indent=2)
            return True
        except IOError:
            return False

    def add_record(self, name, amount, reason, date):
        record = {
            "姓名": name,
            "金额": amount,
            "事由": reason,
            "日期": date
        }
        self.records.append(record)
        return self._save_data()

    def get_all_records(self):
        return self.records

    def get_records_by_name(self, name):
        return [r for r in self.records if r["姓名"] == name]

    def display_records(self, records):
        if not records:
            print("暂无记录")
            return

        total_width = sum(COLUMN_WIDTHS.values())
        print("-" * total_width)
        
        header = (
            pad_to_width("序号", COLUMN_WIDTHS["序号"], "center") +
            pad_to_width("姓名", COLUMN_WIDTHS["姓名"], "center") +
            pad_to_width("金额", COLUMN_WIDTHS["金额"], "center") +
            pad_to_width("事由", COLUMN_WIDTHS["事由"], "center") +
            pad_to_width("日期", COLUMN_WIDTHS["日期"], "center")
        )
        print(header)
        print("-" * total_width)
        
        for idx, record in enumerate(records, 1):
            name_lines = truncate_text(record["姓名"], COLUMN_WIDTHS["姓名"])
            amount_lines = truncate_text(record["金额"], COLUMN_WIDTHS["金额"])
            reason_lines = truncate_text(record["事由"], COLUMN_WIDTHS["事由"])
            date_lines = truncate_text(record["日期"], COLUMN_WIDTHS["日期"])
            
            max_lines = max(len(name_lines), len(amount_lines), len(reason_lines), len(date_lines))
            
            for line in range(max_lines):
                idx_str = str(idx) if line == 0 else ""
                name_str = name_lines[line] if line < len(name_lines) else ""
                amount_str = amount_lines[line] if line < len(amount_lines) else ""
                reason_str = reason_lines[line] if line < len(reason_lines) else ""
                date_str = date_lines[line] if line < len(date_lines) else ""
                
                row = (
                    pad_to_width(idx_str, COLUMN_WIDTHS["序号"], "center") +
                    pad_to_width(name_str, COLUMN_WIDTHS["姓名"], "left") +
                    pad_to_width(amount_str, COLUMN_WIDTHS["金额"], "left") +
                    pad_to_width(reason_str, COLUMN_WIDTHS["事由"], "left") +
                    pad_to_width(date_str, COLUMN_WIDTHS["日期"], "left")
                )
                print(row)
        
        print("-" * total_width)


def display_menu():
    print("\n" + "=" * 40)
    print("          个人记账本")
    print("=" * 40)
    print("1. 记一笔")
    print("2. 查账单")
    print("3. 查个人")
    print("4. 退出程序")
    print("=" * 40)


def add_record_flow(book):
    print("\n--- 记一笔 ---")
    name = input("请输入姓名: ").strip()
    if not name:
        print("姓名不能为空！")
        return

    amount = input("请输入金额: ").strip()
    if not amount:
        print("金额不能为空！")
        return

    reason = input("请输入事由: ").strip()
    if not reason:
        print("事由不能为空！")
        return

    date = input("请输入日期: ").strip()
    if not date:
        print("日期不能为空！")
        return

    if book.add_record(name, amount, reason, date):
        print("\n记录添加成功！")
    else:
        print("\n记录添加失败，请重试！")


def view_all_records_flow(book):
    print("\n--- 所有账单 ---")
    records = book.get_all_records()
    book.display_records(records)


def view_person_records_flow(book):
    print("\n--- 查个人 ---")
    name = input("请输入要查询的姓名: ").strip()
    if not name:
        print("姓名不能为空！")
        return

    records = book.get_records_by_name(name)
    if not records:
        print(f"未找到姓名为 [{name}] 的记录")
        return

    print(f"\n--- [{name}] 的账单记录 ---")
    book.display_records(records)


def main():
    book = AccountBook()

    while True:
        display_menu()
        choice = input("\n请选择操作 (1-4): ").strip()

        if choice == "1":
            add_record_flow(book)
        elif choice == "2":
            view_all_records_flow(book)
        elif choice == "3":
            view_person_records_flow(book)
        elif choice == "4":
            print("\n感谢使用记账本，再见！")
            break
        else:
            print("\n无效的输入，请输入 1-4 之间的数字")


if __name__ == "__main__":
    main()
