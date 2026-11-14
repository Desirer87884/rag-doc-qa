##1
def add(a, b=1):
    return a + b


print(add(1))
print(add(1, 0))


##2
def sum_all(*args):  ##定义时*将参数聚为元组，需要注意的是*arg在普通参数后
    total = sum(args)
    return total
    print(type(args))


a = (1, 2, 3)
total = sum_all(*a)  ##调用时*作为解包的信号
print(total)


##3
def make_counter():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


a = make_counter()
print(a(), a())


##4
def max_num(*args):
    n = len(args)
    max_val = args[0]
    index = 0
    for i in range(1, n):
        if args[i] > max_val:
            max_val = args[i]
            index = i
    return max_val, index


print(max_num(1, 2, 3, 4, 5))
print(max(1, 2, 3, 4, 5))


##5解释 f(x, lst=[]) 为什么是坑
##将lst=[]作为默认参数，会让函数共享一个lst调用
def f(x, lst=[]):
    lst.append(x)
    return lst


print(f(1))
print(f(1), f(2, [0]), f(2))
##本训练卡耗时25分钟
