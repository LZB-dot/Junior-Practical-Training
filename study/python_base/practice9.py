
# 合并列表并去重
list1 = ['M', 'A', 'C', 'E', 'F', 'G', 'H', 'L', 'N', 'I', 'J', 'K', 'O']
list2 = ['X', 'Z', 'T', 'Y', 'D', 'E', 'F', 'G']
list3 = ['W', 'A', 'S', 'D']

# set 去重，但是会打乱顺序，并且不能排序
# sorted 排序，只对可排序的类型（如列表、元组、字符串等）有效
s=set(list1+list2+list3)
ans=sorted(list(s))
print(ans)


# 将如下列表中能被3 或 5整除的元素提出来，并获取这些数字对应的平方，组成一个新的列表。
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

l=[]
for i in list1:
    if(i%3==0 or i%5==0):
        l.append(i**2)
print(l)


# 将如下列表中的正数提取出来，封装为一个新的列表。
list1 = [11, 2, 31, 4, -5, 15, 17, 28, 49, 10, -11, 16, 54, -14, 36, -16, 87, -39]

l.clear()
for i in list1:
    if(i>0):
        l.append(i)
print(l)


# 输入一个字符串, 判断该字符串是否是回文(两边对称)
s=input("请输入一个字符串")
if(s==s[::-1]):
    print("是回文")
else:
    print("不是回文")


# 将用户输入的10个字符串, 反转后全部转换为大写, 然后记录在列表中, 最后将列表内容，遍历输出出来。
l.clear()
for i in range(1,10):
    s=input(f"请输入第{i}个字符串")
    l.append(s[::-1].upper())
print(l)


# 【题目】
# 已知两个班级的学员编号：
# class_a = [101, 102, 105, 108, 102, 110, 105, 112, 108]
# class_b = [105, 106, 108, 109, 111, 101, 113, 106]
#
# 请完成以下操作：
# 1. 合并两个列表的数据，得到合并后的原始列表 merged
# 2. 对 merged 进行列表去重，保留第一次出现的顺序，得到 unique_list
# 3. 使用列表推导式，从 unique_list 中筛选出所有的奇数编号，生成 odd_list，并输出
# 4. 使用列表推导式，odd_list 中每个元素在其基础上加 10000，生成 new_list，并输出


class_a = [101, 102, 105, 108, 102, 110, 105, 112, 108]
class_b = [105, 106, 108, 109, 111, 101, 113, 106]

merged=class_a+class_b
unique_list=[]
for num in merged:
    if num not in unique_list:
        unique_list.append(num)

odd_list=[x for x in unique_list if x%2==1]
print(odd_list)

new_list=[x+10000 for x in odd_list]
print(new_list)
