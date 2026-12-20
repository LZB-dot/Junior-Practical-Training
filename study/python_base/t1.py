
name = "张三"
print(name)

#   注释
# 单行注释（推荐） : # 这是注释
# 多行注释 : """ 这是注释 """


#   变量
# 变量是存储数据的容器，可以存储不同类型的数据，如字符串、数字、布尔值等
# 声明变量：变量名 = 变量值
# 使用变量：变量名


#   标识符
# 标识符是变量、函数、类、模块或包的唯一名称，其实定义标识符，就是起名字
# 标识符的命名规则：
# 1. 标识符只能由字母、数字和下划线组成，且不能以数字开头
# 2. 标识符区分大小写
# 3. 标识符不能是关键字


#   标识符的约定俗成
# 1. 变量名、函数名、模块名：使用小写字母，多个单词之间使用下划线连接
# 2. 类名：使用大写字母开头，多个单词之间使用驼峰式写法
# 3. 名字要见名知义


#   数据类型
# 1. 简单数据类型：int, float, str, bool, None
print("int",10)
print("float",10.5)
print("str","张三")
print("bool",True)
print("bool",1==2)
print("None",None)

# 2. 复杂数据类型（容器、类）：list, tuple, dict, set, class


#   运算符
# 算术运算符：+，-，*，/，//，%，**
print("算术运算符")
print("10 /4=",10/4)  # 除法
print("10 // 4=",10//4)  # 整除
print("10 % 4=",10%4)  # 取余
print("10 ** 4=",10**4)  # 幂

# 赋值运算符：=，+=，-=，*=，/=，//=，%=，**=
# += 是赋值运算符，表示将右边的值赋给左边的变量   # age += 1   age = age + 1

# 比较运算符：==，!=，>，<，>=，<=
print("比较运算符")
print("10 == 4",10==4)
print("10 != 4",10!=4)
print("10 > 4",10>4)
print("10 < 4",10<4)
print("10 >= 4",10>=4)
print("10 <= 4",10<=4)

# 逻辑运算符：and，or，not
print("逻辑运算符")
print("True and True",True and True)
print("True and False",True and False)
print("True or False",True or False)
print("not True",not True)
