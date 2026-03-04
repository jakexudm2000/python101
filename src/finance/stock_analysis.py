# Stock analysis functions
import yfinance
import csv
import os

# 计算 AAPL 这只股票，最近五个交易日的开市价平均值
def open_avg(data):
    sum = 0
    count = 0
    for index, row in data.iterrows():
        d = row.to_dict()
        sum += d["Open"]
        count += 1
    return sum / count

# 输出 AAPL 这只股票，最近五个交易日所有的信息，输出到一个 csv 文件中
def export(data, output_path="data/stock_aapl.csv"):
    # Ensure data directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        rows = [
            ["Time", "Open", "High", "Low", "Close", "Volume"],
        ]

        for index, row in data.iterrows():
            d = row.to_dict()
            rows += [[str(index), d["Open"], d["High"], d["Low"], d["Close"], d["Volume"]]]
        writer.writerows(rows)


if "__main__" == __name__:
    ticker = yfinance.Ticker("AAPL")
    data = ticker.history(period="5d", interval="1d")
    print(open_avg(data))
    export(data)
