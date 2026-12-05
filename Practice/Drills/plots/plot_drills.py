"""PLOT DRILLS: write each plot under its TASK line. Target 2 minutes each, no notes first.
Run the file; each plot must have a title and BOTH axis labels. Peek at plots_gallery.py after."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
df = pd.DataFrame({
    "Class": rng.choice(["A", "B", "C"], 40),
    "Hours": rng.integers(1, 10, 40),
})
df["Score"] = (df["Hours"] * 7 + rng.normal(0, 8, 40)).round().clip(0, 100)
daily = pd.Series([3, 5, 4, 8, 7, 9, 12], index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])

# TASK 1: bar chart of the MEAN Score per Class (groupby, then bar).
avg = df.groupby("Class")["Score"].mean()
plt.figure()
plt.bar(avg.index, avg.values)
plt.xlabel("Class")
plt.ylabel("Score")
plt.title("Mean Score per Class")
plt.show()


# TASK 2: line chart of `daily` with a marker on each point and the day names on the x axis.
plt.figure()
plt.plot(daily.index, daily.values, marker='o')
plt.xlabel("Day")
plt.ylabel("Hours")
plt.title("Daily Hours")
plt.show()


# TASK 3: scatter of Hours (x) against Score (y).
plt.figure()
plt.scatter(df["Hours"], df["Score"])
plt.title("Hours vs Score")
plt.xlabel("Hours")
plt.ylabel("Score")
plt.show()


# TASK 4: histogram of Score with 5 bins.
plt.figure()
plt.hist(df["Score"], bins=5)
plt.title("Histogram of Score")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

# TASK 5: box plot of Score, one box per Class, boxes named A, B, C.
plt.figure()
plt.boxplot([df[df['Class'] == c]['Score'] for c in ['A', 'B', 'C']])
plt.xticks([1, 2, 3], ['A', 'B', 'C'])
plt.title("Score Distribution by Class")
plt.xlabel("Class")
plt.ylabel("Score")
plt.show()


# TASK 6: ONE figure, two charts side by side: bar of `daily` (left), scatter Hours vs Score (right).
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].bar(daily.index, daily.values)
ax[0].set_title("Daily Hours")
ax[0].set_xlabel("Day")
ax[0].set_ylabel("Hours")
ax[1].scatter(df["Hours"], df["Score"])
ax[1].set_title("Hours vs Score")
ax[1].set_xlabel("Hours")
ax[1].set_ylabel("Score")
plt.show()

# TASK 7: two lines on ONE chart (mean Score per Hours for Class A and for Class B), with a legend.
plt.figure()
for c in avg.index:    # for c in ["A", "B"] if only for A and B
    s = df[df["Class"] == c].groupby("Hours")["Score"].mean()
    plt.plot(s.index, s.values, marker="o", label=f"Class {c}")

plt.legend()
plt.title("Mean Score per Hours (Class A vs Class B)")
plt.xlabel("Hours")
plt.ylabel("Mean Score")
plt.show()
