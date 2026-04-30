import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_data(records):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        return True
    except IOError:
        print("保存数据失败！")
        return False


def add_record():
    print("\n--- 记一笔 ---")
    name = input("请输入姓名: ").strip()
    amount = input("请输入金额: ").strip()
    reason = input("请输入事由: ").strip()
    date = input("请输入日期: ").strip()

    record = {
        "姓名": name,
        "金额": amount,
        "事由": reason,
        "日期": date
    }

    records = load_data()
    records.append(record)

    if save_data(records):
        print("记录添加成功！")


def list_records(records=None):
    if records is None:
        records = load_data()

    if not records:
        print("暂无记录！")
        return

    print("\n" + "=" * 80)
    print(f"{'序号':<4}{'姓名':<10}{'金额':<12}{'事由':<30}{'日期':<15}")
    print("-" * 80)
    for idx, record in enumerate(records, start=1):
        print(f"{idx:<4}{record.get('姓名', ''):<10}{record.get('金额', ''):<12}"
              f"{record.get('事由', ''):<30}{record.get('日期', ''):<15}")
    print("=" * 80)


def query_by_name():
    print("\n--- 查个人 ---")
    name = input("请输入要查询的姓名: ").strip()

    if not name:
        print("姓名不能为空！")
        return

    records = load_data()
    matched = [r for r in records if r.get("姓名") == name]

    if not matched:
        print(f"未找到姓名为 '{name}' 的记录！")
        return

    print(f"\n找到 {len(matched)} 条记录：")
    list_records(matched)


def show_menu():
    print("\n" + "=" * 40)
    print("       个人记账本")
    print("=" * 40)
    print("1. 记一笔")
    print("2. 查账单")
    print("3. 查个人")
    print("4. 退出程序")
    print("=" * 40)


def main():
    while True:
        show_menu()
        choice = input("请选择操作 (1-4): ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            list_records()
        elif choice == "3":
            query_by_name()
        elif choice == "4":
            print("\n感谢使用，再见！")
            break
        else:
            print("无效的选择，请重新输入！")


if __name__ == "__main__":
    main()
