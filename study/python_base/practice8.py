
def cal_season(month):
    m=int(month)
    match m:
        case 3|4|5:
            print(f"{m}月是春天")
        case 6|7|8:
            print(f"{m}月是夏天")
        case 9|10|11:
            print(f"{m}月是秋天")
        case _:
            print(f"{m}月是冬天")

if __name__ == "__main__":
    month=input("请输入一个月份")
    cal_season(month)


