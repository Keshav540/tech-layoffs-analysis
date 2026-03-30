# 📊 Tech Hiring & Layoffs Analysis (2000–2025)

An exploratory data analysis of 25 years of workforce dynamics across major technology companies — covering hiring trends, mass layoffs, and the impact of economic crises.

---

## 🖥️ Dashboard Preview

> ![Dashboard Demo](assets/dashboard_demo.mp4)

---

## 📈 Key Charts

### Total Tech Workforce Over Time
![Total Tech Workforce](assets/total_tech_workforce.png)

### Hiring vs Layoffs Over Time
![Hiring vs Layoffs](assets/hiring_vs_layoff.png)

### Workforce Growth by Company
![Workforce Growth by Company](assets/workforce_growth.png)

---

## 🔍 Key Findings

- 📈 Total tech workforce grew **15x** — from ~200,000 in 2000 to over **3 million by 2022**
- 🚀 Hiring exploded in **2020–2021** (COVID remote work boom), with new hires exceeding **670,000 in a single year**
- 📉 Layoffs surged to **200,000+** in **2022–2023** — the largest tech correction in this dataset
- 🏆 **Amazon** grew from near zero to **1.6 million employees** — dwarfing every other tech company
- 🔄 Despite the 2022–2023 correction, total workforce stabilized above **3 million** — not a collapse, a plateau

---

## 📁 Project Structure

```
tech-layoffs-analysis/
│
├── README.md
├── eda/
│   └── analysis.ipynb          ← Full EDA notebook
├── dashboard/
│   └── dashboard.py            ← Interactive Tkinter dashboard
├── data/
│   └── tech_employment.csv     ← Dataset (2000–2025)
└── assets/
    ├── total_tech_workforce.png
    ├── hiring_vs_layoff.png
    ├── workforce_growth.png
    └── dashboard_demo.mp4
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Pandas | Data loading & manipulation |
| NumPy | Numerical operations |
| Matplotlib | Base plotting |
| Seaborn | Statistical visualizations |
| Tkinter | Desktop dashboard UI |

---

## ▶️ How to Run the Dashboard

**1. Clone the repo**
```bash
git clone https://github.com/Keshav540/tech-layoffs-analysis.git
cd tech-layoffs-analysis
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn
```

**3. Run the dashboard**
```bash
python dashboard/dashboard.py
```

> Note: Tkinter comes pre-installed with Python on Windows and Mac. No extra install needed.

---

## 📊 Dataset

- **Source:** [Tech Hiring and Layoffs Workforce Data 2000–2025](https://www.kaggle.com/datasets) — via Kaggle
- **Coverage:** 20+ major tech companies including Amazon, Apple, Microsoft, Meta, Alphabet
- **Records:** 532 rows × 16 columns
- **Key columns:** `new_hires`, `layoffs`, `net_change`, `revenue_billions_usd`, `gdp_growth_us_pct`

---

## 👤 Author

**Keshav Sharma**
[LinkedIn](https://www.linkedin.com/in/keshavsharma001/) • [GitHub](https://github.com/Keshav540)
