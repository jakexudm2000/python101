# Lesson 1: 数据基本类型
# Boolean: True, False
# Number : 1, 2, 3, 4 ...., 100000000
# String: "1", "2", "a", "a_b"
# List: list = ['physics', 'chemistry', 1997, 2000]
# Tuple
# 第一个元素开始的index 0
def print_list() :
    list = ['physics', 'chemistry', 1997, 2000]
    print(list)
    return
# Example：如果只打印列表中第一个元素？
def print_first() :
    list = ['physics', 'chemistry', 1997, 2000]
    print(list[0])
    return
# Example：如果只打印列表中最后一个元素？
def print_last() :
    list = ['physics', 'chemistry', 1997, 2000]
    print(list[-1])
    return
def replace_first():
    list = ['physics', 'chemistry', 1997, 2000]
    list[0] = 'new_physics'
    print(list)
    return
# Example: 我想把倒数第二个元素替换成"Deming"

# char => string
# Example: 给定一个字符串 string，我想只打印字符串的第一个字符和最后一个字符
# def print_str() :
#     s = "mingming"
#     print(s[0], end='')
#     print(s[-1])
#     return

# Example: 给定一个字符串 string，我想打印除了第一个的所有字符
# def print_str() :
#     s = "mingming"
#     print(s[1:])
#     print(s[1:8])
#     [1,8) => 1,2,3,4,5,6,7
#     return
# Example: 给定一个字符串 string，我想打印除了最后一个的所有字符
def print_str() :
    s = "mingming"
    print(s[0:-1])
    print(s[-2:])
    return

# Tuple: tuple = ('physics', 'chemistry', 1997, 2000) # readonly list
def print_tuple() :
    tuple1 = ('physics', 'chemistry', 1997, 2000)
    print(tuple1)
    return

if __name__ == "__main__":
    print_list()
    print_first()
    print_last()
    replace_first()
    print_str()
    print_tuple()
