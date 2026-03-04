# Lesson 4: 循环语句 loop
# def loop():
    # # print 1-10
    # num = 1
    # # 条件判断
    # while num <= 10 :
    #     # 逻辑执行
    #     print(num)
    #     num = num + 1
# Example: 从1-10，我想把所有的基数和所有的偶数单独相加，最后打印两个数（一个是所有基数的总和，一个是所有偶数的总和）
# def addon():
#     # 初始化变量
#     num = 1
#     sumOdd = 0
#     sumEven = 0
#
#     # 循环，计算总和
#     while num <= 10:
#         if num % 2 == 1:
#             sumOdd += num
#         else:
#             sumEven += num
#         num = num + 1
#
#     # 打印变量
#     print(sumOdd)
#     print(sumEven)

# Example: 逢7游戏，当遇到7的倍数(或者有7的数字)，就拍手（print("clap")），其他的就单纯的输出
def every7(upper):
    num = 1

    while num < upper :
        # if num % 7 % 2 % 2 != 1 :
        if num % 7 != 0:
            ####
            # 1077 => "1077"
            numStr = str(num)

            isContains7 = False
            # 判断数字里面是否有7
            for char in numStr:
                if char == '7' :
                    isContains7 = True
                    break

            if isContains7:
                print("clap")
            else:
                print(num)

            # 如果有7，print clap
            # 如果不满足，就打印数字本身 print num
            ####
        else:
            print ("clap")
        num += 1

# 给一个list，包含0-10天的每一天的price，某几天可能price为空（-1），如果price为空，则使用前一天的price来进行计算，最后算出十天计算后价格的平均值
def avg(prices):
    # num = 1
    # while num <=10:
    #     for char in prices:
    #     if num == -1:
    #         isnnil = False
    #
    #             char = num -1
    #             continue
    #        num +=1

    sum = 0
    prev = 0
    for p in prices :
        if p != -1 :
            sum += p
            prev = p
        else:
            sum += prev
    print(sum/len(prices))

if __name__ == "__main__":
    every7(30)
    avg([10, 20, -1, 30, 40, -1, 50, 60, 70, 80])
