
def check_odd_even(num):
    if num%2==0:
        print(f"{num}是偶数")
    else:
        print(f"{num}是奇数")

def check_child_adult(age):
    if age>=18:
        print(f"{age}岁是成年人")
    else:
        print(f"{age}岁是未成年人")

def check_positive_negative(num):
    if num>0:
        print(f"{num}是正数")
    elif num<0:
        print(f"{num}是负数")
    else:
        print(f"{num}是零")

def check_score(score):
    if score>=60:
        print(f"{score}分是及格")
    else:
        print(f"{score}分是不及格")

if __name__ == "__main__":
    a=input("请输入一个整数")
    check_odd_even(int(a))
    b=input("请输入一个年龄")
    check_child_adult(int(b))
    c=input("请输入一个整数")
    check_positive_negative(int(c))
    d=input("请输入一个成绩")
    check_score(float(d))
