
#   流程控制
# 1. 顺序结构：按顺序执行
# 2. 选择结构：根据条件执行不同的代码
# 3. 循环结构：重复执行代码

#   选择结构
# 1. 单分支结构：if
age = 17
if age >= 18:
    print("成年人")
    print("我是if语句")

print("我不属于if语句的代码")

# 2. 双分支结构：if-else
if age >= 18:
    print("成年人")
    print("我是if语句")
else:
    print("未成年人")
    print("我是else语句")

# 3. 多分支结构：if-elif-else
if age >= 18:
    print("成年人")
    print("我是if语句")
elif age >= 12:
    print("青少年")
    print("我是elif语句")
elif age >= 6:
    print("儿童")
    print("我是elif语句")
else:
    print("未成年人")
    print("我是else语句")

#   循环结构

# 计算1-100的和
sum = 0
i = 1
while i<=100:
    sum += i
    i += 1
print(sum)
print("1-100的和为：",sum)


#   range()函数：生成一个整数序列，从0开始，默认步长为1 左闭右开
sum = 0
for j in range(1,101):
    sum += j
print(sum)
print("1-100的和为：",sum)

#   pass语句：占位语句，用于占位，不执行任何操作
for j in range(1,11):
    pass


#   容器：一个容器内可以存储多个元素
# 单列容器：list、tuple、set
# 双列容器：dict 一个元素包括k:v这两列

#   list：列表
list1 = [1,2,3,4,5,6,7,8,9,10]
print(list1)
print(list1[0])
# 通过切片查看范围,[start:end:step] ,start和end都是下标，从0开始，end是不包含的
print(list1[0:5])
print(list1[0:5:2])
# 添加列表元素
# 1. append()方法：在列表的最后添加一个元素
# 2. extend()方法：在列表的最后添加一个列表元素
# 区别：append()方法只能添加一个元素，extend()方法可以添加多个元素
list1.append(11)
print(list1)
list1.append([11,12])
print(list1)
list1.extend([13])
print(list1)
list1.extend([14,15])
print(list1)

print("---------------------------------------")
#   tuple：元组
# 元组不能用来修改，只能定义和查看，其他的和列表一样
# 列表和元组内元素的特点：
# 1、有序的(索引从0开始)
# 2、可重复的
# 3、存储的元素可以是不同类型
# 4、元组内元素不能被修改，只能被查看
tuple1 = (1,2,3,4,5,6,7,8,9,10,10)
print(tuple1)
print(tuple1[0])
print(tuple1[0:5])
print(tuple1[0:5:2])

print("---------------------------------------")
#   set：集合
# 集合是无序的，不重复的，只能存储不可变类型
# 定义一个集合  使用{}来定义
set1 = {1,2,3,4,5,6,7,8,9,10,10}
print(set1)
set1.add(5)
print(set1)


print("---------------------------------------")
#   dict：字典
# 字典是一种无序的、可变的、可重复的容器
# 字典的元素是键值对(key:value)
# 字典的键必须是不可变类型，值可以是任意类型
# 字典的键必须是唯一的，值可以重复
# 定义一个字典  使用{}来定义
dict1 = {"name":"张三","age":18,"sex":"男"}
print(dict1)
print(dict1["name"])
print(dict1["age"])
print(dict1["sex"])
# 修改字典元素，有则修改，无则添加
dict1["name"] = "李四"
dict1["address"] = "北京"
print(dict1)
print("---------------------------------------")
# 遍历字典
for k in dict1:
    print(k,dict1[k])
print("---------------------------------------")
# 遍历操作2
# items(): 返回一个包含所有键值对的列表，每个键值对都是一个元组
# [ ("name","张三"), ("age",18), ("sex","男") ]
# 注意：python中元组里边的()是可以去掉的
# for (key,value) in dict1.items():
for k,v in dict1.items():
    print(k,v)

print("---------------------------------------")
#   函数：函数是可重复使用的代码块，可以避免代码重复，提高代码效率
# 注意事项：Java中没有函数的概念，只有方法，Python中既有函数，又有方法，函数是独立存在的，方法是依附于类存在的
# 编程思想：面向过程、面向对象
# 函数：面向过程的编程思想
# 类：面向对象的编程思想

# 定义函数 关键字def
def my_function():
    """
    这是一个简单的函数定义
    功能：打印一段固定的文本信息
    """
    print("这是我的函数")  # 使用print函数输出文本信息

# 使用函数
my_function()

# 函数的参数
# 定义一个函数，带参数无返回值的函数
def sum(num1, num2,symbol):
    if symbol == "+":
        print("num1 + num2 = ", num1 + num2)
# 调用函数
# 方式1：位置参数
sum(10,20,"+")
sum(10,"+",20)
print("---------------------------------------")
# 方式2：关键字参数
sum(num1=10,num2=20,symbol="+")
sum(num2=20,symbol="+",num1=10)


def cal(num1, num2,symbol):
    if symbol == "+":
        return num1 + num2
    elif symbol == "-":
        return num1 - num2
    elif symbol == "*":
        return num1 * num2
    elif symbol == "/":
        return num1 / num2
    else:
        print("symbol参数错误")

print(cal(10,20,"+"))


#   面向对象
# 类：类是一种数据类型，用于创建对象
# 对象：对象是一种类的实例，用于表示具体的实体

#   类的定义
# 定义一个类  使用class来定义
# object: 是一个空类，所有类的父类都是object
class Person(object):
    name = "张三"
    age = 18
    sex = "男"

    # 这个def定义的方法，用于初始化对象的属性
    # __init__：构造方法，用于创建对象时调用
    #方法都有self参数，self参数是对象本身，用于访问对象的属性和方法
    def __init__(self):
        print("这是构造方法")
        self.name = "李四"
        self.age = 20
        self.sex = "男"

    def eat(self):
        print("吃")

peo = Person()
peo.eat()
print(peo.name)
print(peo.age)
print(peo.sex)
