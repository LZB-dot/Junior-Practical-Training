
def cal_money(price):
    if(price<100):
        print(f"{price}无折扣")
    elif(price<300):
        print(f"{price}打九五折")
    elif(price<500):
        print(f"{price}打九折")
    else:
        print(f"{price}打八折")

if __name__ == "__main__":
    price=float(input("请输入一个价格"))
    cal_money(price)
