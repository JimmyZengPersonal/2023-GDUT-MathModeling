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
cols = 8
arr2 = np.zeros((rows, cols))
for i in range(len(arr2)):
    arr2[i][1] = arr1[i % len(arr1)]
    arr2[i][0] = (i + 1)
#print(arr2)

#前七个和后七个数据处理（实际移动平均值）
sum1 = 0
sum3 = 0
for i in range(7):
    for t in range(2 * i + 1):
        sum1 += arr2[t][1]
    arr2[i][2] = sum1 / (2 * i + 1)
    sum1 = 0
    arr2[i][3] = (arr2[i][1] - arr2[i][2]) * (arr2[i][1] - arr2[i][2])
for i in range(7):
    for t in range(2 * i + 1):
        sum3 += arr2[99-t][1]
    arr2[99-i][2] = sum3 / (2 * i + 1)
    sum3 = 0
    arr2[99-i][3] = (arr2[99-i][1] - arr2[99-i][2]) * (arr2[99-i][1] - arr2[99-i][2])

#中间数据处理
sum5 = 0
sum6 = 0
for i in range(len(arr2)-14):
    sum5 = arr2[i][1] + arr2[i + 1][1] + arr2[i + 2][1] + arr2[i + 3][1] + arr2[i + 4][1] + arr2[i + 5][1] + \
           arr2[i + 6][1] + arr2[i + 7][1] + arr2[i + 8][1] + arr2[i + 9][1] + arr2[i + 10][1] + arr2[i + 11][1] + \
           arr2[i + 12][1] + arr2[i + 13][1] + arr2[i + 14][1]
    arr2[i + 7][2] = sum5 / 15
    arr2[i + 7][3] = (arr2[i + 7][1] - arr2[i + 7][2]) * (arr2[i + 7][1] - arr2[i + 7][2])
    sum5 = 0
for i in range(len(arr2) - 14):
    sum6 = arr2[i][3] + arr2[i + 1][3] + arr2[i + 2][3] + arr2[i + 3][3] + arr2[i + 4][3] + arr2[i + 5][3] + \
           arr2[i + 6][3] + arr2[i + 7][3] + arr2[i + 8][3] + arr2[i + 9][3] + arr2[i + 10][3] + arr2[i + 11][3] + \
           arr2[i + 12][3] + arr2[i + 13][3] + arr2[i + 14][3]
    arr2[i + 7][4] = sum6 / 15
    sum6 = 0
    arr2[i + 7][5] = math.sqrt(arr2[i + 7][4])
    arr2[i + 7][6] = arr2[i + 7][2] + 2 * arr2[i + 7][5]
    arr2[i + 7][7] = arr2[i + 7][2] - 2 * arr2[i + 7][5]

#前七个和后七个数据处理（移动方差,上下限）
sum2 = 0
sum4 = 0
for i in range(7):
    for t in range(2 * i + 1):
        sum2 += arr2[t][3]
    arr2[i][4] = sum2 / (2 * i + 1)
    sum2 = 0
for i in range(7):
    for t in range(2 * i + 1):
        sum2 += arr2[99-t][3]
    arr2[99-i][4] = sum2 / (2 * i + 1)
    sum2 = 0
for i in range(7):
    arr2[i][5] = math.sqrt(arr2[i][4])
    arr2[i][6] = arr2[i][2] + 2 * arr2[i][5]
    arr2[i][7] = arr2[i][2] - 2 * arr2[i][5]
    arr2[99 - i][5] = math.sqrt(arr2[99 - i][4])
    arr2[99 - i][6] = arr2[99 - i][2] + 2 * arr2[99 - i][5]
    arr2[99 - i][7] = arr2[99 - i][2] - 2 * arr2[99 - i][5]
#print(arr2)

#判断数据是否异常
def check1(arr2):
    for i in range(len(arr2)):
        if arr2[i][1] > arr2[i][6]:
            print("第",i+1,"天水表差值" " : ",arr2[i][1])

def check2(arr2):
    for i in range(len(arr2)):
        if arr2[i][1] < arr2[i][7]:
            print("第",i+1,"天水表差值" ": ",arr2[i][1])

print("超出移动上限:")
result1 = check1(arr2)
print(result1)
print("超出移动下限:")
result2 = check2(arr2)
print(result2)

#对应的折线图
plt.rc('font',family='SimHei')
plt.rc('font',size = 10)
plt.rcParams['axes.unicode_minus'] = False
plt.xlim(0, 100)
x = arr2[:, 0]
y1 = arr2[:, 1]
y2 = arr2[:, 6]
y3 = arr2[:, 7]
plt.plot(x,y1,'-ob',label = '水表差值')
plt.plot(x,y2,'-c',label = '上限')
plt.plot(x,y3,'-y',label = '下限')
plt.legend()
plt.show()
#plt.savefig("region_.svg", dpi=300, format="svg")