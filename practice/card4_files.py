##1
def checkinformation(f: str):
    num = 0
    for line in f:
        num += 1
    print(len(f))


with open("practice/data/sample.txt", "r", encoding="utf-8") as f:
    data1 = list(f)
with open("practice/data/sample.txt", "r", encoding="utf-8") as f:
    data2 = f.read()
    print("行数 = ", len(data1))
    print("字符总数(含换行) =", len(data2))
    print("字符总数(不含换行) =", len(data2) - len(data1))
    print(f.closed)
print(f.closed)

with open("practice/data/sample.txt", "r", encoding="utf-8") as f:
    data3 = f.read()
    data4 = data3.split("\n")
    print("行数 = ", len(data4) - 1)
    print("字符总数(含换行) =", len(data3))
    print("字符总数(不含换行) =", len(data3) - len(data4) + 1)
    print(f.closed)
print(f.closed)
##2
import csv

with open("practice/data/scores.csv", "r", encoding="utf-8") as file:
    data5 = csv.reader(file)
    total = 0
    line = 0
    for row in data5:
        if not line == 0:
            total += int(row[2])
        line += 1
    print(f.closed)
    print(float(total / (line - 1)))
##3
import json

d = {"name": "张三", "age": 20, "skills": ["python", "git"]}
with open("practice/data/me.json", "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False)
with open("practice/data/me.json", "r", encoding="utf-8") as f:
    d2 = json.load(f)
print(d == d2)
##4
try:
    with open("data/sample.txt", "r", encoding="utf-8") as f:
        z = f.read()
except FileNotFoundError:
    print("捕获到异常： [Errno 2] No such file or directory: '不存在.txt'")
else:
    print("没有异常才会执行")
finally:
    print("无论如何都会执行")
