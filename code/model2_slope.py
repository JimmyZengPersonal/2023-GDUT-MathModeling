import os
import pandas as pd
import numpy as np
import math
import pylab as plt

# 读取Excel文件（按脚本位置定位 data 目录，可在任意工作目录运行）
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '数据文件.xls')
df = pd.read_excel(DATA_PATH)
n = int(input("请输入所要检测的地区：region_"))
# 提取第n列数据并转换为数组
arr1 = df.iloc[:, n].values
#print(arr1)
rows = 100
cols = 9
arr2 = np.zeros((rows, cols))
for i in range(len(arr2)):
    arr2[i][1] = arr1[i % len(arr1)]
    arr2[i][0] = (i + 1)
#print(arr2)


#数据处理
arr2[0][2] = 0
sum4 = 0
for i in range(len(arr2)-1):
    arr2[i+1][2] = arr2[i+1][1] - arr2[i][1]
for i in range(3):
    for t in range(2 * i + 1):
        sum4 += arr2[t][2]
    arr2[i][3] = sum4 / (2 * i + 1)
    sum4 = 0
sum5 = 0
for i in range(3):
    for t in range(2 * i + 1):
        sum5 += arr2[99-t][2]
    arr2[99-i][3] = sum5 / (2 * i + 1)
    sum5 = 0

sum1 = 0
for i in range(len(arr2)-6):
    sum1 = arr2[i][2] + arr2[i+1][2] + arr2[i+2][2] + arr2[i+3][2] + arr2[i+4][2] + arr2[i+5][2] + arr2[i+6][2]
    arr2[i + 3][3] = sum1 / 7
    sum1 = 0
arr2[97][3] = (arr2[95][2] + arr2[96][2] + arr2[97][2] + arr2[98][2] + arr2[99][2]) / 5
arr2[98][3] = (arr2[97][2] + arr2[98][2] + arr2[99][2]) / 3
arr2[99][3] = arr2[99][2]

sum2 = 0
sum3 = 0
for i in range(len(arr2)):
    arr2[i][4] = (arr2[i][2] - arr2[i][3]) * (arr2[i][2] - arr2[i][3])
    sum2 += arr2[i][4]
    sum3 += arr2[i][2]
for i in range(len(arr2)):
    arr2[i][5] = 2 * math.sqrt(sum2 / 100) + (sum3 / 100)
    arr2[i][6] = -2 * math.sqrt(sum2 / 100) + (sum3 / 100)
    arr2[i][7] = 3 * math.sqrt(sum2 / 100) + (sum3 / 100)
    arr2[i][8] = -3 * math.sqrt(sum2 / 100) + (sum3 / 100)
#print(arr2)


#判断数据是否异常
def check1(arr2):
    for i in range(len(arr2)):
        if arr2[i][2] > arr2[i][7]:
            print(i+1, " : ",arr2[i][2])

def check2(arr2):
    for i in range(len(arr2)):
        if arr2[i][5] < arr2[i][2] <= arr2[i][7]:
            print("第",i+1,"天斜率真实值" " : ",arr2[i][2])

def check3(arr2):
    for i in range(len(arr2)):
        if arr2[i][2] < arr2[i][6]:
            print("第",i+1,"天斜率值" " : ", arr2[i][2])

print("region_",n)
print("超出移动上限2: ")
result1 = check1(arr2)
print(result1)
print("超出移动上限1但未超出移动上限2: ")
result2 = check2(arr2)
print(result2)
print("超出移动下限1: ")
result3 = check3(arr2)
print(result3)


#对应的折线图
plt.rc('font',family='SimHei')
plt.rc('font',size = 4)
plt.rcParams['axes.unicode_minus'] = False
plt.xlim(0, 100)
x = arr2[:, 0]
y1 = arr2[:, 2]
y2 = arr2[:, 5]
y3 = arr2[:, 6]
y4 = arr2[:, 7]
plt.plot(x,y1,'-or',label = '斜率真实值')
plt.plot(x,y2,'-b',label = '上限1')
plt.plot(x,y3,'-m',label = '下限1')
plt.plot(x,y4,'-g',label = '上限2')
plt.legend()
plt.show()
#plt.savefig("region_.svg", dpi=300, format="svg")