"""10日隔夜跳空 · higher scores rank first."""


def baseline(data):
    gap = data["open"] / data["prev"] - 1
    return -gap.abs().rolling(10).mean()


GRID = [10, 20, 40]


def modified(data, window):
    # Retain gap magnitude but charge twice as much for gap-down days.
    gap = data["open"] / data["prev"] - 1
    loss = gap.clip(lower=0) - 2 * gap.clip(upper=0)
    return -loss.rolling(window).mean()
