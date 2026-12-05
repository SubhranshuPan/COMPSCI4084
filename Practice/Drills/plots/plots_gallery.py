"""Plot gallery: one small function per chart type. Run it: python3 plots_gallery.py
Each chart opens in a window (close it to see the next). Copy the function you need."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---- sample data (stands in for the exam CSV) ----
rng = np.random.default_rng(1)
df = pd.DataFrame({
    "Product":  rng.choice(["Biscuits", "Sweets", "Water", "Juice"], 60),
    "Quantity": rng.integers(1, 10, 60),
    "Month":    rng.integers(1, 5, 60),
})
df["Price"] = df["Product"].map({"Biscuits": 2.0, "Sweets": 1.5, "Water": 1.0, "Juice": 3.0})
df["Total"] = df["Quantity"] * df["Price"]

qty = df.groupby("Product")["Quantity"].sum()          # Series: index = product, values = totals
month = df.groupby("Month")["Total"].sum()             # index = month number


def bar():
    plt.figure(figsize=(7, 4))                         # NEW figure for EVERY chart
    plt.bar(qty.index, qty.values)                     # x = categories, height = numbers
    plt.title("Quantity per product")                  # title + BOTH labels = marks
    plt.xlabel("Product"); plt.ylabel("Quantity")
    plt.show()


def barh():
    plt.figure()
    plt.barh(qty.index, qty.values)                    # horizontal: now ylabel is the category axis
    plt.title("Quantity per product"); plt.xlabel("Quantity"); plt.ylabel("Product")
    plt.show()


def line():
    plt.figure()
    plt.plot(month.index, month.values, marker="o")    # order matters: sort x first for a time series
    plt.xticks(month.index, ["Jan", "Feb", "Mar", "Apr"])   # replace 1..4 by names
    plt.title("Sales per month"); plt.xlabel("Month"); plt.ylabel("Total")
    plt.show()


def scatter():
    plt.figure()
    plt.scatter(df["Quantity"], df["Total"])           # both sequences the SAME length
    plt.title("Quantity vs Total"); plt.xlabel("Quantity"); plt.ylabel("Total")
    plt.show()


def hist():
    plt.figure()
    plt.hist(df["Total"], bins=8)                      # ONE numeric column; bins = number of buckets
    plt.title("Distribution of Total"); plt.xlabel("Total"); plt.ylabel("Frequency")
    plt.show()


def box():
    names = list(qty.index)
    groups = [df.loc[df["Product"] == p, "Total"] for p in names]   # one list per box
    plt.figure()
    plt.boxplot(groups)                                # box = middle 50%, line = median, dots = outliers
    plt.xticks(range(1, len(names) + 1), names)        # boxes are numbered from 1; works in every version
    plt.title("Total by product"); plt.xlabel("Product"); plt.ylabel("Total")
    plt.show()


def pie():
    plt.figure()
    plt.pie(qty.values, labels=qty.index, autopct="%1.1f%%")   # shares of a whole
    plt.title("Share of quantity")                     # no axes, so no xlabel/ylabel
    plt.show()


def multi_line_legend():
    plt.figure()
    for p in qty.index:                                # one line per product
        s = df[df["Product"] == p].groupby("Month")["Total"].sum()
        plt.plot(s.index, s.values, marker="o", label=p)   # label= feeds the legend
    plt.legend()                                       # ONE legend call, after all the lines
    plt.title("Monthly total per product"); plt.xlabel("Month"); plt.ylabel("Total")
    plt.show()


def side_by_side():
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))      # 1 row, 2 columns -> ax[0], ax[1]
    ax[0].bar(qty.index, qty.values)
    ax[0].set_title("Bar"); ax[0].set_xlabel("Product"); ax[0].set_ylabel("Quantity")   # ax.set_* not plt.*
    ax[1].hist(df["Total"], bins=8)
    ax[1].set_title("Histogram"); ax[1].set_xlabel("Total"); ax[1].set_ylabel("Frequency")
    plt.tight_layout()                                 # stops labels overlapping
    plt.show()


def from_pandas():
    qty.plot(kind="bar", title="Quantity per product", xlabel="Product", ylabel="Quantity")
    plt.show()                                         # kinds: bar barh line hist pie box; scatter needs x= y=


def training_loss():                                   # the PyTorch task's plot
    losses = list(np.exp(-np.linspace(0, 4, 100)))     # stand-in for losses.append(loss.item())
    plt.figure()
    plt.plot(losses)
    plt.title("Training loss"); plt.xlabel("Epoch"); plt.ylabel("MSE loss")
    plt.show()


if __name__ == "__main__":
    for f in (bar, barh, line, scatter, hist, box, pie, multi_line_legend,
              side_by_side, from_pandas, training_loss):
        print("showing", f.__name__)
        f()
