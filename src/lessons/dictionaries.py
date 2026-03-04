# Lesson 5：字典
def dictionary():
    d = {
        "key1" : "value",
        "key2" : "value",
        "key3" : "value",
    }
    d["key8"] = "value8"
    d["key1"] = "value1"
    del d["key1"]
    print(d["key1"])

if __name__ == "__main__":
    dictionary()
