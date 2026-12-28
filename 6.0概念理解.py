import requests   # 第三方库，需要先 pip install requests

# 本机开着 Clash 代理，Python 3.8 会把系统代理读错，这里不走系统代理、直接连
s = requests.Session()
s.trust_env = False

r = s.get("https://api.github.com/users/huaiyunqi")
print(r.status_code)   # 200 → 成功
print(r.json())        # 响应体：一个字典（GitHub 返回的 JSON）

r2 = s.get("https://api.github.com/users/没有这个人")
print(r2.status_code)  # 404 → 找不到