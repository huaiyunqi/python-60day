# 待办清单 5.0（带错误处理版）
# 在 4.0（自动存档版）的基础上：凡是"用户可能乱输"或"文件可能出问题"的地方，都加了保护

import datetime
import json

FILENAME = "todos.json"


# ========== 存档 1：开局读档（带兜底） ==========
def load_todos():
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []                     # 第一次运行：还没存档，给个空清单
    except json.JSONDecodeError:
        print("⚠ todos.json 的内容坏了，先当作空清单。")
        return []


# ========== 存档 2：存盘（带兜底） ==========
def save_todos(todos):
    try:
        with open(FILENAME, "w", encoding="utf-8") as f:
            json.dump(todos, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print("⚠ 保存失败：", e)


# ========== 小工具：问优先级，问对了才放行 ==========
def ask_level():
    while True:
        level = input("优先级？(高/中/低，直接回车=中) ").strip()
        if level == "":
            return "中"
        if level in ("高", "中", "低"):
            return level
        print("只能输 高 / 中 / 低，请重输")


# ========== 功能 1：添加 ==========
def add_todo(todos):
    task = input("要做什么？").strip()
    if task == "":
        task = "（没写内容）"

    date = input("哪天做？(直接回车=今天) ").strip()
    if date == "":
        date = str(datetime.date.today())

    level = ask_level()

    todo = {"任务": task, "日期": date, "优先级": level}
    todos.append(todo)
    print("已添加：", todo)


# ========== 功能 2：列出 ==========
def show_todos(todos):
    if len(todos) == 0:
        print("清单还是空的")
    else:
        for i in range(len(todos)):
            t = todos[i]
            print(i + 1, "|", t["任务"], "|", t["日期"], "|", t["优先级"])


# ========== 功能 3：删除（带兜底） ==========
def delete_todo(todos):
    if len(todos) == 0:
        print("清单是空的，没得删")
        return

    show_todos(todos)

    try:
        num = int(input("删第几个？"))
    except ValueError:
        print("⚠ 要输入数字哦，比如 2")
        return

    index = num - 1
    if 0 <= index < len(todos):
        gone = todos.pop(index)
        print("已删除：", gone["任务"])
    else:
        print("没有这个编号")


# ========== 功能 4：按优先级排列 ==========
def sort_by_level(todos):
    if len(todos) == 0:
        print("清单还是空的")
        return

    rank = {"高": 1, "中": 2, "低": 3}
    ordered = sorted(todos, key=lambda t: rank.get(t["优先级"], 2))

    print("--- 按优先级排好了 ---")
    for i in range(len(ordered)):
        t = ordered[i]
        print(i + 1, "|", t["任务"], "|", t["日期"], "|", t["优先级"])


# ========== 主程序 ==========
def main():
    todos = load_todos()      # 开局先读档

    while True:
        print("")
        print("1 添加   2 列出   3 删除   4 优先级排列   5 退出")
        choice = input("请选择：").strip()

        if choice == "1":
            add_todo(todos)
            save_todos(todos)     # 改了清单 → 存盘
        elif choice == "2":
            show_todos(todos)
        elif choice == "3":
            delete_todo(todos)
            save_todos(todos)     # 改了清单 → 存盘
        elif choice == "4":
            sort_by_level(todos)
        elif choice == "5":
            print("再见！")
            break
        else:
            print("只能输 1 到 5")


main()
