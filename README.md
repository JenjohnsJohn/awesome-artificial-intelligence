# Awesome Artificial intelligence

Report a majority-class baseline before comparing models.

## Decision

A classifier that always predicts the dominant label gets 90% accuracy on nine negatives and one positive. Its mean recall across both classes is only 50%. Fit the majority choice on training data and evaluate on held-out examples. This synthetic exercise costs zero API calls.

## Reading path

1. [Choose a dummy classifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html)
2. [Compare balanced accuracy](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.balanced_accuracy_score.html)
3. [Prevent split leakage](https://scikit-learn.org/stable/modules/cross_validation.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def negative_baseline(labels):
    if set(labels) != {0, 1}:
        return None
    return labels.count(0) / len(labels), 0.5

assert negative_baseline([0]*9+[1]) == (0.9,0.5)
assert negative_baseline([0,1]) == (0.5,0.5)
assert negative_baseline([1]) is None
```

## Limitations

Binary labels and a fixed negative prediction only. Both classes must occur for this comparison. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
