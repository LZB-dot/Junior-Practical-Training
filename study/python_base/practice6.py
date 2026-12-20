
def check_grade(score):
    if(score>100 or score<0):
        print(f"{score}分是无效成绩")
    elif(score>=90):
        print(f"{score}分是优秀")
    elif(score>=80):
        print(f"{score}分是良好")
    elif (score >= 70):
        print(f"{score}分是中等")
    elif(score>=60):
        print(f"{score}分是及格")
    else:
        print(f"{score}分是不及格")


if __name__ == "__main__":
    score=float(input("请输入一个成绩"))
    check_grade(score)
