# day1.1 变成函数
def 自我介绍():
    name = input("你叫什么？")
    print("大家好，我叫", name)

自我介绍()

# day2 变成函数（有用到参数 + 返回值）
def 判断成年(age):
    if age < 18:
        return "未成年"
    elif age == 18:
        return "刚成年"
    else:
        return "已成年"

print(判断成年(int(input("你几岁？"))))