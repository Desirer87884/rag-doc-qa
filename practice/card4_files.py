##1


with open("data/sample.txt", "r", encoding="utf-8") as f:
    data1 = list(f)
with open("data/sample.txt", "r", encoding="utf-8") as f:
    data2 = f.read()
    print("行数 = ", len(data1))  # 行数 =  5
    print("字符总数(含换行) =", len(data2))  # 字符总数(含换行) = 110
    print("字符总数(不含换行) =", len(data2) - len(data1))  # 字符总数(不含换行) = 105


with open("data/sample.txt", "r", encoding="utf-8") as f:
    data3 = f.read()
    data4 = data3.split("\n")
    print("行数 = ", len(data4) - 1)  # 行数 =  5
    print("字符总数(含换行) =", len(data3))  # 字符总数(含换行) = 110
    print("字符总数(不含换行) =", len(data3) - len(data4) + 1)  # 字符总数(不含换行) = 105
    print(f.closed)  # False
print(f.closed)  # True
##2
import csv

with open("data/scores.csv", "r", encoding="utf-8") as file:
    data5 = csv.reader(file)
    total = 0
    line = 0
    for row in data5:
        if not line == 0:
            total += int(row[2])
        line += 1
    print(f.closed)  # True
    print(float(total / (line - 1)))  # 87.0
##3
import json

d = {"name": "张三", "age": 20, "skills": ["python", "git"]}
with open("data/me.json", "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False)
with open("data/me.json", "r", encoding="utf-8") as f:
    d2 = json.load(f)
print(d == d2)  # True
##4
try:
    with open("practice/data/sample.txt", "r", encoding="utf-8") as f:
        z = f.read()
except FileNotFoundError:
    print("捕获到异常： [Errno 2] No such file or directory: '不存在.txt'")
else:
    print("没有异常才会执行")
finally:
    print("无论如何都会执行")
