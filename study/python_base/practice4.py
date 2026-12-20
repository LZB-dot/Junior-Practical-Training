
#   input拿到的都是字符串，需要转换为数值类型
def cal_trapezoid_square():
    a=input("请输入上底")
    b=input("请输入下底")
    h=input("请输入高")
    print("梯形的面积为：",(int(a)+int(b))/2*float(h))

def cal_cycle_square():
    a=input("请输入半径")
    print("圆的面积为：",3.14*float(a)**2)

def cal_BMI():
    a=input("请输入体重（单位kg）")
    b=input("请输入身高（单位m）")
    print("BMI值为：",float(a)/(float(b)**2))

def cal_sum():
    a=input("请输入苹果单价")
    b=input("请输入重量")
    print((f"苹果的单价：{a},重量：{b},总价：{float(a)*float(b)}"))

def cal_average():
    a=input("请输入语文成绩")
    b=input("请输入数学成绩")
    c=input("请输入英语成绩")
    total=float(a)+float(b)+float(c)
    avg=float(total)/3
    print(f"总和:{total},平均分:{avg}")


if __name__ == "__main__":
    cal_trapezoid_square()
    cal_cycle_square()
    cal_BMI()
    cal_sum()
    cal_average()
    print("\n")
