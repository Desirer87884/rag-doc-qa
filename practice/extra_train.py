##1
t1 = "a b a c b a"
count1 = {}
for i in t1.split(" "):
    count1[i] = count1.get(i, 0) + 1
print(sorted(count1.items(), key=lambda x: -x[1])[:1])
t2 = "hello"
count2 = {}
for i in t2:
    count2[i] = count2.get(i, 0) + 1
print(sorted(count2.items(), key=lambda x: -x[1])[:1])
t3 = [1, 2, 2, 3, 3, 3]
count3 = {}
for i in t3:
    count3[i] = count3.get(i, 0) + 1
print(sorted(count3.items(), key=lambda x: -x[1])[:1])
t4 = "张三,李四,张三,王五,张三"
count4 = {}
for i in t4.split(","):
    count4[i] = count4.get(i, 0) + 1
print(sorted(count4.items(), key=lambda x: -x[1])[:1])
t5 = ["py", "git", "py"]
count5 = {}
for i in t5:
    count5[i] = count5.get(i, 0) + 1
print(sorted(count5.items(), key=lambda x: -x[1])[:1])
##2
import csv

with open("practice/data/scores.csv", "r", encoding="utf-8") as f:
    data = csv.DictReader(f)
    line = 0
    total = 0
    for row in data:
        print(row)
        line += 1
        total += int(row["分数"])
    print("...一共", line, "行...")
    print("平均分", float(total / line))
