##1
nums = [1, 2, 3, 4, 5]
notoddsnums = [x for x in nums if x % 2 == 0]
print(notoddsnums)
"""（使用逻辑，先遍历（若有条件还要筛选）再进行表达式的求值）
列表推导式笔记
[表达式 for 变量 in 列表] 
[out_exp_res for out_exp in input_list]

或者 

[表达式 for 变量 in 列表 if 条件]
[out_exp_res for out_exp in input_list if condition]

字典推导式
{ key_expr: value_expr for value in collection }

或

{ key_expr: value_expr for value in collection if condition }
集合推导式
{ expression for item in Sequence }
或
{ expression for item in Sequence if conditional }
元组推导式
(expression for item in Sequence )
或
(expression for item in Sequence if conditional )
"""
##2
nums1 = [3, 1, 2]
print(sorted(nums1))


def sort_nums(nums):
    n = len(nums)
    for i in range(n):
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                mid = nums[j]
                nums[j] = nums[j + 1]
                nums[j + 1] = mid
                print("第", i, "轮 换了一次 →", nums)
    return nums


print(sort_nums(nums1))

##3
text = {"apple": 3, "banana": 1, "orange": 2}

print(text.get("grape", 0))
print(text)
print(text.setdefault("grape", 0))
print(text)
##4
text1 = [{"n": "a", "v": 3}, {"n": "b", "v": 1}, {"n": "c", "v": 2}]
print(sorted(text1, key=lambda x: -x["v"]))

##5
s = "hello world hello hello"
count = {}

for i in s.split():
    count[i] = count.get(i, 0) + 1
for k, v in sorted(count.items(), key=lambda x: -x[1])[:3]:
    print(k, v)

##用时45分钟
