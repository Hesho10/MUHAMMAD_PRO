"""Titanic survival analysis - cleaning + visualization dashboard."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/titanic.csv")

# ---------- Cleaning ----------
df["age"] = df["age"].fillna(df["age"].median())
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])
df = df.drop(columns=["deck"])  # ~77% missing
df["age_group"] = pd.cut(df["age"], [0, 12, 18, 35, 60, 100],
                         labels=["Child", "Teen", "Young adult", "Adult", "Senior"])

# ---------- Key numbers ----------
overall = df["survived"].mean() * 100
by_sex = df.groupby("sex")["survived"].mean() * 100
by_class = df.groupby("class", observed=True)["survived"].mean().reindex(["First", "Second", "Third"]) * 100
by_age = df.groupby("age_group", observed=True)["survived"].mean() * 100
print(f"Passengers: {len(df)} | Overall survival: {overall:.1f}%")
print(by_sex.round(1).to_string()); print(by_class.round(1).to_string()); print(by_age.round(1).to_string())

# ---------- Dashboard ----------
BLUE, ORANGE, GREEN, GRAY = "#1f6feb", "#f0653a", "#2da44e", "#6e7781"
fig, ax = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle("Titanic Passengers: Who Survived?", fontsize=20, fontweight="bold")

def bar(a, series, color, title):
    bars = a.bar(series.index.astype(str), series.values, color=color)
    a.set_title(title, fontweight="bold"); a.set_ylabel("Survival rate (%)"); a.set_ylim(0, 100)
    a.spines[["top", "right"]].set_visible(False)
    for b in bars:
        a.text(b.get_x() + b.get_width()/2, b.get_height() + 1.5, f"{b.get_height():.0f}%", ha="center", fontweight="bold")

bar(ax[0, 0], by_sex, [ORANGE, BLUE], "Survival rate by sex")
bar(ax[0, 1], by_class, GREEN, "Survival rate by passenger class")
bar(ax[1, 0], by_age, GRAY, "Survival rate by age group")

ax[1, 1].hist([df[df.survived == 0]["age"], df[df.survived == 1]["age"]], bins=15,
              stacked=True, color=[ORANGE, GREEN], label=["Did not survive", "Survived"])
ax[1, 1].set_title("Age distribution", fontweight="bold")
ax[1, 1].set_xlabel("Age"); ax[1, 1].set_ylabel("Passengers"); ax[1, 1].legend(frameon=False)
ax[1, 1].spines[["top", "right"]].set_visible(False)

fig.text(0.5, 0.01, f"Overall survival rate: {overall:.0f}% of {len(df)} passengers", ha="center", color=GRAY)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig("charts/titanic_dashboard.png", dpi=150)
print("saved charts/titanic_dashboard.png")
