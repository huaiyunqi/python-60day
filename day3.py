# ========== 1. 建列表：一排带编号的格子，编号从 0 开始 ==========
fruits = ["苹果", "香蕉", "橘子"]

# ---------- 查 ----------
print(fruits[0])        # 看第 0 格 → 苹果
print (len(fruits))        # 一共几格 → 3
print("苹果" in fruits)# 苹果在不在里面 → True

fruits.append("zyn")          # 加到最后
fruits.insert(1,"hwx") # 插到第 1 格，后面全体往后挪
print("--- 我的清单 ---")
for i in range(len(fruits)):     # range(3) 造出 0 1 2，for 一个个拿出来放进 i
    print(i, fruits[i])          # 缩进这行，每拿一次就做一次

for f in fruits:                 # 不用编号时更省事，直接一个个拿内容
    print("我有", f)

# ========== 3. while：条件还成立就一直做 ==========
print("--- 一个个吃掉 ---")
while len(fruits) > 0:           # 只要清单里还有东西
    print("吃掉", fruits.pop())   # 每次删一个，清单越来越短
print("吃完了")                   # 条件不成立，循环结束