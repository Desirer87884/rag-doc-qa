from datetime import datetime

##1
text = "a,b,c"
print(text.split(","))
##2
symbol = "-"
text1 = ["x", "y", "z"]
print(symbol.join(text1))
##3
text2 = "2026-11-13"
print(text2.split("-"))
for i in text2.split("-")[:2]:
    int_i = int(i)
    print(int_i)

print(datetime.strptime(text2, "%Y-%m-%d"))

##4
text3 = " Hello World "
print(text3.strip().lower())
print(text3.lstrip().lower())
print(text3.rstrip().lower())

##5
text4 = "hello"
count = {}
for i in text4:
    count[i] = count.get(i, 0) + 1
print(count)
for k, v in sorted(count.items(), key=lambda x: -x[1]):
    print(k, v)

##耗时23分钟
