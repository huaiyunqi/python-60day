# Python 60 天 · 第 1 周

从 0 开始学 Python 的第 1 周记录。

每天一个的小练习，从 `print` 一直做到一个能存档、能容错的命令行待办清单。

## 这一周学了什么

| 天 | 学了什么 | 对应文件 |
|---|---|---|
| 第 1 天 | 环境、编辑器—代码文件—解释器；变量、字符串、数字、`print` | `day1.py`、`day1.1.py` |
| 第 2 天 | `input`、类型转换、`if / elif / else`、比较运算符 | `day2.py` |
| 第 3 天 | `for` / `while`、`range`、列表的增删改查 | `day3.py`、`list_demo.py`、`day3.1.py` |
| 第 4 天 | 字典、键值对、嵌套结构、遍历字典 | `todo2.py`、`todo3.py` |
| 第 5 天 | 函数（定义、参数、返回值、作用域）、重构 | `day5.py`、`day5.1.py`、`day5.2.py` |
| 第 5 天续 | 文件读写 `with open`、JSON 存档、`try / except` 错误处理 | `day5.4.py` |
| 第 6 天 | Git + GitHub：`add` / `commit` / `push` | 这个仓库 |

## 最终作品：待办清单 5.0

文件：`day5.4.py`

```bash
python day5.4.py
```

功能：

1. 添加：任务 + 日期（直接回车 = 今天）+ 优先级（高 / 中 / 低）
2. 列出
3. 删除
4. 按优先级排列（高 → 中 → 低）
5. 退出

特点：

- 数据存在同目录的 `todos.json`，**关掉程序再打开，清单还在**
- 输错优先级会重新问；删除时输入字母不会崩；`todos.json` 不存在或内容坏了也能正常启动

## 文件说明

| 文件 | 说明 |
|---|---|
| `day1.py` / `day1.1.py` | 自我介绍生成器（固定内容版 / `input` 输入版） |
| `day2.py` | 输入年龄，判断未成年 / 刚成年 / 已成年 |
| `day3.py` | 列表的增删改查 + 遍历练习 |
| `list_demo.py` | 列表 + `for` + `range` + `while` 综合小案例 |
| `day3.1.py` / `todo.py` | 待办清单 1.0：列表版（添加 / 列出 / 删除） |
| `todo2.py` | 待办清单 2.0：用字典存，带日期和优先级 |
| `todo3.py` | 待办清单 2.1：加了按优先级排列 |
| `day4.py` | 自己动手写的字典版 + 排序 |
| `day5.py` | 函数小练习：`加(a, b)` 与 `return` |
| `day5.1.py` | 待办清单 3.0：每个功能一个函数 |
| `day5.2.py` / `day5.2 json.py` | 待办清单 4.0：JSON 自动存档 |
| `5.3试做.py` | 自己动手试做的存档版 |
| `day5.4.py` | **待办清单 5.0：最终版，带错误处理** |
| `找错练习/1.py` ~ `5.py` | 五种报错的找错练习（TypeError / FileNotFoundError / SyntaxError / KeyError / NameError） |

## 运行环境

Python 3.8 以上，不需要安装任何第三方库（只用到自带的 `datetime` 和 `json`）。

## 每天用 Git 提交

```bash
git add .
git commit -m "今天做了什么"
git push
```
