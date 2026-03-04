# Lesson 2: 进阶，变量的计算
def calculate():
    # Number
    a = 1
    b = 2
    # print(a + b)
    # + - * /
    # print(a / b)
    # %
    # print(1 % 2)
    # # String
    # s1 = "physics"
    # s2 = "chemistry"
    # print(s1 + " "+ s2)
    #
    # # List
    # l1 = ["a", "b", 1, 2]
    # l2 = ["c", "d", 2, 3]
    # print(l1 + l2)
    return

# Exec: 有两个数字，我想给这两个数字交换位置
def swap():
    a = 1
    b = 2

    # Start
    # c = a
    # a = b
    # b = c

    a, b, = b, a
    # End

    print(a)
    print(b)

if __name__ == "__main__":
    calculate()
    swap()
