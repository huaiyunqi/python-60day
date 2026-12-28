# 待办清单 3.0
# 新增：菜单 5，按优先级从高到低排列显示

import datetime   # 只是为了拿"今天"的日期

todos = []        # 一个装字典的列表

while True:
    print("")
    print("1 添加   2 列出   3 删除   4 退出   5 优先级排列")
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

    elif choice == "5":
        # ===== 新增的排序功能 =====
        if len(todos) == 0:
            print("清单还是空的")
        else:
            # 第 1 步：给三个优先级各发一个"分数"
            # 分数越小越靠前，所以 高=1、中=2、低=3
            rank = {"高": 1, "中": 2, "低": 3}

            # 第 2 步：sorted() 把清单重新排一遍
            #   key= 后面告诉它"按什么排"
            #   lambda t: ... 是一个临时的小函数，t 就是每一条待办
            #   它的意思是：这条待办该按几分排？去 rank 里查它的优先级
            #   rank.get(..., 2) 是保险：万一用户输了别的字，就当中等处理
            ordered = sorted(todos, key=lambda t: rank.get(t["优先级"], 2))

            # 第 3 步：把排好序的新清单念出来
            print("--- 按优先级排好了 ---")
            for i in range(len(ordered)):
                t = ordered[i]
                print(i + 1, "|", t["任务"], "|", t["日期"], "|", t["优先级"])

    elif choice == "4":
        print("再见！")
        break

    else:
        print("只能输 1 到 5")
