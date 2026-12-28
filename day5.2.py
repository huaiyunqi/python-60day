# 待办清单 4.0（自动存档版）
# 在函数版的基础上只多做了一件事：清单存进 todos.json，关掉程序再打开还在

import datetime
import json

FILENAME = "todos.json"   # 存档文件名，写在一处，下面都用它


# ========== 存档 1：开局读档 ==========
def load_todos():
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)      # 文件里的 JSON → 变回 Python 的列表
    except FileNotFoundError:
        return []                    # 第一次运行还没有这个文件 → 给你一个空清单


# ========== 存档 2：每次改完就存盘 ==========
def save_todos(todos):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)   # 列表 → 写进文件


# ========== 功能 1：添加 ==========
def add_todo(todos):
    task = input("要做什么？")
    date = input("哪天做？(直接回车=今天) ")
    if date == "":
        date = str(datetime.date.today())

    level = input("优先级？(高/中/低，直接回车=中) ")
    if level == "":
        level = "中"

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


# ========== 功能 3：删除 ==========
def delete_todo(todos):
    if len(todos) == 0:
        print("清单是空的，没得删")
        return

    show_todos(todos)

    index = int(input("删第几个？")) - 1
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
    todos = load_todos()      # ← 变化 1：不再从空列表开始，开局先读档

    while True:
        print("")
        print("1 添加   2 列出   3 删除   4 优先级排列   5 退出")
        choice = input("请选择：")

        if choice == "1":
            add_todo(todos)
            save_todos(todos)     # ← 变化 2：加了新东西，立刻存盘
        elif choice == "2":
            show_todos(todos)
        elif choice == "3":
            delete_todo(todos)
            save_todos(todos)     # ← 变化 2：删掉了一条，立刻存盘
        elif choice == "4":
            sort_by_level(todos)  # 排序只是换个顺序看看，清单本身没变，不用存
        elif choice == "5":
            print("再见！")
            break
        else:
            print("只能输 1 到 5")


main()
