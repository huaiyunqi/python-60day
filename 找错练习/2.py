# 找出错误：它会报什么错？错在哪一行？怎么改？
# 错：FileNotFoundError —— "我的笔记.txt" 这个文件不存在
# 改：用 try / except 兜底，文件不在也不崩
try:
    with open("我的笔记.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("找不到这个文件，请检查文件名或路径")
