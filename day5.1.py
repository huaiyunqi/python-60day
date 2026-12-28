# 待办清单 3.0（函数版）
# 跟以前相比，唯一的区别：每个功能都搬进了一个函数，主程序只负责"叫名字"

import datetime


# ========== 功能 1：添加 ==========
def add_todo(todos):          # todos 是参数，意思是"把清单递给我"
    task = input("要做什么？")
    date = input("哪天做？(直接回车=今天) ")
    if date == "":
        date = str(datetime.date.today())

    level = input("优先级？(高/中/低，直接回车=中) ")
    if level == "":
        level = "中"

    todo = {"任务": task, "日期": date, "优先级": level}
    todos.append(todo)        # 往清单里加一条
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
        return                # return 在这里的作用：直接结束这个函数，不往下走了

    show_todos(todos)         # 直接叫上面那个函数，不用把代码再抄一遍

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


# ========== 主程序：只干两件事——显示菜单、按选择叫对应的函数 ==========
def main():
    todos = []                # 清单在这里出生，每次调用功能都把它发出去

    while True:
        print("")
        print("1 添加   2 列出   3 删除   4 优先级排列   5 退出")
        choice = input("请选择：")

        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            show_todos(todos)
        elif choice == "3":
            delete_todo(todos)
        elif choice == "4":
            sort_by_level(todos)
        elif choice == "5":
            print("再见！")
            break
        else:
            print("只能输 1 到 5")

main()  # 这一行是"开机键"，不写它整个程序什么都不会发生
