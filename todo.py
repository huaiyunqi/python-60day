# 待办清单：用一个列表记事，用 while 一直循环，用 for 列出来

todos = []   # 空的列表，以后往里面装事情

while True:   # 条件永远成立 → 一直循环，直到遇到 break
    print("")
    print("1 添加   2 列出   3 删除   4 退出")
    choice = input("请选择：")

    if choice == "1":
        item = input("要做什么？")          # 增
        todos.append(item)                 # append：加到最后
        print("已添加：", item)

    elif choice == "2":
        if len(todos) == 0:                # 查：一共几件事
            print("清单还是空的")
        else:
            for i in range(len(todos)):    # range 造出 0 1 2...，for 一个个拿出来
                print(i + 1, todos[i])     # 显示时从 1 开始，所以要 +1

    elif choice == "3":
        if len(todos) == 0:
            print("清单是空的，没得删")
        else:
            for i in range(len(todos)):    # 先列出来，让你看清编号
                print(i + 1, todos[i])
            num = int(input("删第几个？"))   # input 拿到的是文字，要 int 转成数字
            index = num - 1                # 你看到的编号从 1 开始，列表编号从 0 开始
            if 0 <= index < len(todos):    # 编号在合理范围内
                print("已删除：", todos.pop(index))   # 删：pop 按位置删
            else:
                print("没有这个编号")

    elif choice == "4":
        print("再见！")
        break                              # break：跳出循环

    else:
        print("只能输 1 到 4")
