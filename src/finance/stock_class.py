# Stock class with analysis methods

import yfinance

class Stock:
    def __init__(self, name, data):
        self.name = name
        self.data = data

    def sum(self, field):
        sum = 0
        for index, row in self.data.iterrows():
            d = row.to_dict()
            sum += d[field]
        return sum

    # Hint: integer list, list.sort()
    def median(self, field):
        list = []
        for index, row in self.data.iterrows():
            d = row.to_dict()
            list += [d[field]]
        list.sort()
        # len 7, 7/2 = 3.5, 7//2 = 3
        return list[len(list)//2]

    def top_n(self, field, n):
        list = []
        for index, row in self.data.iterrows():
            d = row.to_dict()
            list += [d[field]]
        # 由大到小sort
        list.sort(reverse=True)
        return list[:n]

def result(stocks):
    for stock in stocks:
        print("====== Result of " + stock.name)
        print("sum: " + str(stock.sum("Open")))
        print("median: " + str(stock.median("Open")))
        print("top_n: " + str(stock.top_n("Open", 3)))

if __name__ == "__main__":
    # 获取交易数据
    ticker1 = yfinance.Ticker("AAPL")
    ticker2 = yfinance.Ticker("TSLA")
    ticker3 = yfinance.Ticker("AMZN")
    ticker4 = yfinance.Ticker("META")

    data1 = ticker1.history(period="10d", interval="1d")
    data2 = ticker2.history(period="10d", interval="1d")
    data3 = ticker3.history(period="10d", interval="1d")
    data4 = ticker4.history(period="10d", interval="1d")

    # 完成class里面的成员变量和成员方法

    # 将四只股票的交易数据都转换成对象
    stock1 = Stock("AAPL", data1)
    stock2 = Stock("TSLA", data2)
    stock3 = Stock("AMZN", data3)
    stock4 = Stock("META", data4)

    # 调用result函数，查看执行结果
    stocks = [stock1, stock2, stock3, stock4]
    result(stocks)
