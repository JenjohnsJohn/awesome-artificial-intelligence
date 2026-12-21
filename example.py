def negative_baseline(labels):
    if set(labels) != {0, 1}:
        return None
    return labels.count(0) / len(labels), 0.5


if __name__ == "__main__":
    assert negative_baseline([0]*9+[1]) == (0.9,0.5)
    assert negative_baseline([0,1]) == (0.5,0.5)
    assert negative_baseline([1]) is None
    print("All examples passed")
