# Laptop Data Visualizations

A set of Matplotlib visualizations exploring a small laptop dataset (brand, RAM, storage, price, and rating), built as a Day 28 project combining everything learned about charting in Python.

## Charts included

1. **Bar chart** (`exercise_3_1.png`) — average price per brand
2. **Scatter plot with annotation** (`exercise_3_2.png`) — RAM vs price, with an arrow pointing out the highest-rated laptop
3. **Scatter plot with legend** (`exercise_3_4.png`) — RAM vs price, split by brand so each one shows as its own color
4. **Line chart** (`exercise_3_5.png`) — laptop ratings sorted from lowest to highest, showing the overall spread

## What I learned

- Line charts only make sense on data that has a real order — sorting a column first (`sort_values()`) and resetting its index (`reset_index(drop=True)`) makes an otherwise meaningless line chart actually show something real
- `legend()` only works if each plotted group is given a `label=` first
- `annotate()` needs a real chart drawn underneath it first — it only adds a label and arrow, it doesn't draw data on its own
- The difference between `xy` (the point being pointed at) and `xytext` (where the label itself sits)

## Dataset

`laptops.csv` — 20 laptops across 6 brands, with RAM, storage, price, and rating columns.

## How to run

```
python visualizations.py
```