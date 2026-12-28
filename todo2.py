# 待办清单 2.0
# 每条待办不再是一个词，而是一个"字典"：任务 + 日期 + 优先级
# 整个清单就是"一堆字典"排成的列表

import datetime   # 只是为了拿"今天"的日期，一行就够

todos = []        # 一个装字典的列表

while True:
    print("")
    print("1 添加   2 列出   3 删除   4 退出")
    choice = input("请选择：")

    if choice == "1":
        task = input("要做什么？")
        date = input("哪天做？(直接回车=今天) ")
        if date == "":                                  # 偷懒就自动填今天
            date = str(datetime.date.today())

        level = input("优先级？(高/中/低，直接回车=中) ")
        if level == "":
            level = "中"

        todo = {"任务": task, "日期": date, "优先级": level}   # 一个字典 = 一条待办
        todos.append(todo)                                    # 字典装进列表
        print("已添加：", todo)

    elif choice == "2":
        if len(todos) == 0:
            print("清单还是空的")
        else:
            for i in range(len(todos)):        # 有几条就转几圈
                t = todos[i]                   # 先把第 i 条字典拿出来
                print(i + 1, "|", t["任务"], "|", t["日期"], "|", t["优先级"])

    elif choice == "3":
        if len(todos) == 0:
            print("清单是空的，没得删")
        else:
            for i in range(len(todos)):
                t = todos[i]
                print(i + 1, "|", t["任务"], "|", t["日期"], "|", t["优先级"])
            index = int(input("删第几个？")) - 1   # 你看到的编号从 1 开始
            if 0 <= index < len(todos):
                gone = todos.pop(index)          # 删掉整条字典
                print("已删除：", gone["任务"])
            else:
                print("没有这个编号")

    elif choice == "4":
        print("再见！")
        break

    else:
        print("只能输 1 到 4")
