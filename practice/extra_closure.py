##4-1
def make_counter():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


c1 = make_counter()
c2 = make_counter()


##print(c1(), c1(), c1())  # 期望 1 2 3
##print(c2())  # 期望 1   ← 不是 4
##4-2
def make_adder(n: int):
    total = 0
    total += n

    def adder(m=0):
        """nonlocal total
        total+=m
        return total"""  ##这里用图去想，就是total这个变量在adder()这个域且也在make_adder()这个域内，
        ##这会导致print(add5(-1))结果为7
        ##要想保证print(add5(-1))为4，那么返回的结果不能是这种变量，它得是仅在add5()内的变量
        nonlocal total
        new_total = 0
        new_total += total + m
        return new_total

    return adder


add5 = make_adder(5)
add100 = make_adder(100)
print(add5(3))  # 期望 8
print(add5(-1))  # 期望 4
print(add100(3))  # 期望 103


##4-3
import time


def timer(fn):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        print(fn.__name__, round(time.perf_counter() - start, 4))
        return result

    return wrapper


@timer
def slow():
    time.sleep(0.2)
    return "done"


print(slow())

# @app.get("/health")里的@app.get只是app.get(...)这个函数被调用，它返回的东西再套在下面的函数上
