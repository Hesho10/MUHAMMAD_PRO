# Titanic Survival Visualization

A small data-visualization project that explores which passengers survived the Titanic disaster.

## Dataset

- Source: the Titanic dataset from the [seaborn-data repository](https://github.com/mwaskom/seaborn-data)
- 891 passengers, 15 columns (survival, class, sex, age, fare, embarkation town, ...)
- File: `data/titanic.csv`

## Data cleaning

- Missing `age` values filled with the median age
- Missing `embark_town` values filled with the most common town
- `deck` column dropped (about 77% missing)
- New column `age_group` (Child, Teen, Young adult, Adult, Senior)

## Key insights

| Question | Finding |
|---|---|
| Overall survival rate | 38% |
| Women vs men | 74% vs 19% |
| First vs Third class | 63% vs 24% |
| Children (under 12) | 58% survived, the highest of any age group |
| Seniors (over 60) | 23% survived, the lowest |

![Dashboard](charts/titanic_dashboard.png)

## How to run

```bash
pip install -r requirements.txt
python analysis.py
```

The dashboard is saved to `charts/titanic_dashboard.png`.

## Project structure

```
titanic-visualization/
├── data/titanic.csv
├── charts/titanic_dashboard.png
├── analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Tools

Python, pandas, matplotlib

## Next steps

- Repeat the analysis in Tableau or Power BI
- Add a chart for fare vs survival
