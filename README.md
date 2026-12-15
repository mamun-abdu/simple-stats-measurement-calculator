# simple-stats-measurement-calculator

A small Python script that works on a hardcoded list of numbers and prints its sum, count, mean, and median.

## How to run

You need Python 3. There is nothing else to install.

```bash
python main.py
```

## What it does

`main.py` defines this sample dataset:

```python
data = [15, 22, 34, 45, 22, 67, 89, 22, 45]
```

It then prints the dataset and four values:

- **Total Sum**: `sum(data)`
- **Count of Items**: `len(data)`
- **Calculated Mean**: sum divided by count
- **Calculated Median**: the list is sorted, and the value at position `count // 2` is used

To try other numbers, edit the `data` list in `main.py`.

## Files

- `main.py`: the calculator
- `README.md`: this file
