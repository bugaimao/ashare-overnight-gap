"""10日隔夜跳空 · higher scores rank first."""


def baseline(data):
    gap = data["open"] / data["prev"] - 1
    return -gap.abs().rolling(10).mean()
