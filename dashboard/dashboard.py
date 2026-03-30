"""
Tech Hiring & Layoffs Dashboard — Tkinter Version (Full EDA Edition)
=====================================================================
Run:  python tkinter_dashboard.py
CSV must be in the same folder.
"""

import tkinter as tk
from tkinter import ttk
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────
# 1.  LOAD DATA
# ─────────────────────────────────────────────────────────────
df = pd.read_csv("../data/tech_employment.csv")

COMPANIES       = sorted(df["company"].unique().tolist())
RECESSION_YEARS = [2001, 2002, 2008, 2009, 2020, 2023]

# ─────────────────────────────────────────────────────────────
# 2.  DARK-THEME COLOUR PALETTE
# ─────────────────────────────────────────────────────────────
BG      = "#0f1117"
CARD    = "#1a1d27"
ACCENT  = "#4f8ef7"
RED     = "#f75f5f"
GREEN   = "#4fda9a"
YELLOW  = "#f7c948"
PURPLE  = "#b57bee"
TEXT    = "#e8eaf6"
SUBTEXT = "#8b8fa8"

plt.rcParams.update({
    "figure.facecolor": CARD,    "axes.facecolor": CARD,
    "axes.edgecolor":  "#2e3250","axes.labelcolor": TEXT,
    "xtick.color":     SUBTEXT,  "ytick.color":    SUBTEXT,
    "text.color":      TEXT,     "grid.color":     "#2e3250",
    "grid.linestyle":  "--",     "grid.alpha":     0.6,
    "legend.facecolor":CARD,     "legend.edgecolor":"#2e3250",
})

def fmt_k(x, _): return f"{x/1000:.0f}k"
def fmt_m(x, _): return f"{x/1_000_000:.1f}M"

def embed(fig, parent, ref=None):
    if ref and ref[0]:
        ref[0].get_tk_widget().destroy()
    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    if ref is not None:
        ref[0] = canvas
    return canvas

# ─────────────────────────────────────────────────────────────
# 3.  MAIN WINDOW
# ─────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("⚡  Tech Hiring & Layoffs  |  2001–2025")
root.configure(bg=BG)
root.geometry("1300x800")
root.minsize(1100, 700)

hdr = tk.Frame(root, bg=BG, pady=10)
hdr.pack(fill="x", padx=20)
tk.Label(hdr, text="⚡  Tech Hiring & Layoffs Dashboard",
         font=("Helvetica", 20, "bold"), bg=BG, fg=TEXT).pack(side="left")
tk.Label(hdr, text="25 Companies · 2001–2025 · Python & Tkinter",
         font=("Helvetica", 10), bg=BG, fg=SUBTEXT).pack(side="left", padx=15)

style = ttk.Style()
style.theme_use("default")
style.configure("TNotebook",     background=BG, borderwidth=0)
style.configure("TNotebook.Tab", background=CARD, foreground=SUBTEXT,
                padding=[14, 8], font=("Helvetica", 10, "bold"))
style.map("TNotebook.Tab",
          background=[("selected", ACCENT)],
          foreground=[("selected", "#ffffff")])

nb = ttk.Notebook(root)
nb.pack(fill="both", expand=True, padx=20, pady=(0, 12))

tab_ov    = tk.Frame(nb, bg=BG)
tab_wf    = tk.Frame(nb, bg=BG)
tab_hl    = tk.Frame(nb, bg=BG)
tab_rec   = tk.Frame(nb, bg=BG)
tab_macro = tk.Frame(nb, bg=BG)
tab_co    = tk.Frame(nb, bg=BG)
tab_cmp   = tk.Frame(nb, bg=BG)

nb.add(tab_ov,    text="  📊 Overview  ")
nb.add(tab_wf,    text="  👥 Workforce Growth  ")
nb.add(tab_hl,    text="  📈 Hiring vs Layoffs  ")
nb.add(tab_rec,   text="  🔴 Recession Impact  ")
nb.add(tab_macro, text="  🌍 Macro Context  ")
nb.add(tab_co,    text="  🏢 Company Deep-Dive  ")
nb.add(tab_cmp,   text="  ⚖️ Compare  ")

# ─────────────────────────────────────────────────────────────
# TAB 1 — OVERVIEW
# ─────────────────────────────────────────────────────────────
def build_overview():
    kpi_row = tk.Frame(tab_ov, bg=BG)
    kpi_row.pack(fill="x", padx=10, pady=10)

    kpis = [
        ("Total Layoffs",    f"{df['layoffs'].sum():,.0f}",        RED),
        ("Total New Hires",  f"{df['new_hires'].sum():,.0f}",      GREEN),
        ("Net Workforce Δ",  f"{df['net_change'].sum():+,.0f}",    ACCENT),
        ("Peak Layoff Year", str(df.groupby('year')['layoffs'].sum().idxmax()), YELLOW),
        ("Most Layoffs Co.", df.groupby('company')['layoffs'].sum().idxmax(), PURPLE),
    ]
    for title, val, color in kpis:
        c = tk.Frame(kpi_row, bg=CARD, padx=16, pady=14,
                     highlightbackground=color, highlightthickness=2)
        c.pack(side="left", expand=True, fill="both", padx=6)
        tk.Label(c, text=title, font=("Helvetica", 9), bg=CARD, fg=SUBTEXT).pack(anchor="w")
        tk.Label(c, text=val,   font=("Helvetica", 15, "bold"), bg=CARD, fg=color).pack(anchor="w")

    fig, ax = plt.subplots(figsize=(12, 4.5))
    fig.subplots_adjust(left=0.14, right=0.95, top=0.88, bottom=0.12)
    data = df.groupby("company")["layoffs"].sum().sort_values(ascending=False).head(10)
    cols = [RED if v == data.max() else ACCENT for v in data.values]
    ax.barh(data.index[::-1], data.values[::-1], color=cols[::-1], height=0.6)
    ax.set_title("Top 10 Companies by Total Layoffs (2001–2025)", fontsize=12, pad=10)
    ax.set_xlabel("Total Employees Laid Off")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    ax.grid(axis="x")
    for bar in ax.patches:
        w = bar.get_width()
        ax.text(w + data.max()*0.01, bar.get_y()+bar.get_height()/2,
                f"{w:,.0f}", va="center", fontsize=8, color=SUBTEXT)

    cf = tk.Frame(tab_ov, bg=BG)
    cf.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    embed(fig, cf)

build_overview()

# ─────────────────────────────────────────────────────────────
# TAB 2 — TOTAL WORKFORCE GROWTH  (Hero chart from EDA)
# ─────────────────────────────────────────────────────────────
def build_workforce():
    wf = df.groupby("year")["employees_end"].sum().reset_index()

    fig, ax = plt.subplots(figsize=(13, 5.5))
    fig.subplots_adjust(left=0.09, right=0.97, top=0.88, bottom=0.12)

    ax.fill_between(wf["year"], wf["employees_end"], color=ACCENT, alpha=0.15)
    ax.plot(wf["year"], wf["employees_end"], color=ACCENT, linewidth=2.5,
            marker="o", markersize=6)

    for start, end in [(2001,2002),(2008,2009),(2020,2020),(2022,2023)]:
        ax.axvspan(start-0.4, end+0.4, color=RED, alpha=0.08)

    events = {2001:"Dot-com\nCrash", 2008:"Financial\nCrisis",
              2020:"COVID-19", 2023:"Tech\nCorrection"}
    for yr, label in events.items():
        yv = wf[wf["year"]==yr]["employees_end"].values
        if len(yv):
            ax.annotate(label, xy=(yr, yv[0]), xytext=(yr, yv[0]*1.07),
                        fontsize=8, color=RED, ha="center",
                        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))

    ax.set_title("Total Tech Workforce Over Time — 25 Major Companies (2001–2025)",
                 fontsize=13, pad=12)
    ax.set_xlabel("Year"); ax.set_ylabel("Total Employees")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_m))
    ax.grid(axis="y")
    patch = mpatches.Patch(color=RED, alpha=0.3, label="Recession / Correction Period")
    ax.legend(handles=[patch], fontsize=9, loc="upper left")

    embed(fig, tab_wf)

build_workforce()

# ─────────────────────────────────────────────────────────────
# TAB 3 — HIRING vs LAYOFFS
# ─────────────────────────────────────────────────────────────
def build_hiring_layoffs():
    trend = df.groupby("year")[["new_hires","layoffs","net_change"]].sum().reset_index()

    fig, axes = plt.subplots(2, 1, figsize=(13, 7), gridspec_kw={"height_ratios":[2,1]})
    fig.subplots_adjust(left=0.09, right=0.97, top=0.92, bottom=0.08, hspace=0.35)
    fig.suptitle("Hiring vs Layoffs — Industry-Wide (2001–2025)", fontsize=13)

    axes[0].fill_between(trend["year"], trend["new_hires"], color=GREEN, alpha=0.25, label="New Hires")
    axes[0].plot(trend["year"], trend["new_hires"], color=GREEN, linewidth=2)
    axes[0].fill_between(trend["year"], trend["layoffs"], color=RED, alpha=0.25, label="Layoffs")
    axes[0].plot(trend["year"], trend["layoffs"], color=RED, linewidth=2)
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[0].legend(fontsize=10); axes[0].grid(axis="y"); axes[0].set_ylabel("Employees")

    nc_cols = [GREEN if v>=0 else RED for v in trend["net_change"]]
    axes[1].bar(trend["year"], trend["net_change"], color=nc_cols, edgecolor="none")
    axes[1].axhline(0, color=SUBTEXT, linewidth=0.8)
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[1].set_title("Net Workforce Change Per Year", fontsize=10)
    axes[1].set_ylabel("Net Δ"); axes[1].grid(axis="y")

    embed(fig, tab_hl)

build_hiring_layoffs()

# ─────────────────────────────────────────────────────────────
# TAB 4 — RECESSION IMPACT
# ─────────────────────────────────────────────────────────────
def build_recession():
    rec_df      = df[df["year"].isin(RECESSION_YEARS)]
    net_by_year = rec_df.groupby("year")["net_change"].sum().reset_index()
    lay_by_co   = rec_df.groupby("company")["layoffs"].sum().sort_values(ascending=False).head(10)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.88, bottom=0.12, wspace=0.35)
    fig.suptitle("Impact of Major Economic Events on Tech Employment", fontsize=13)

    cols = [GREEN if v>=0 else RED for v in net_by_year["net_change"]]
    axes[0].bar(net_by_year["year"].astype(str), net_by_year["net_change"],
                color=cols, edgecolor="none", width=0.55)
    axes[0].axhline(0, color=SUBTEXT, linewidth=0.8)
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[0].set_title("Net Workforce Change in Recession / Correction Years", fontsize=10)
    axes[0].set_xlabel("Year"); axes[0].set_ylabel("Net Change"); axes[0].grid(axis="y")

    event_names = {"2001":"Dot-com","2002":"Dot-com","2008":"GFC",
                   "2009":"GFC","2020":"COVID-19","2023":"Tech Correction"}
    for bar, yr in zip(axes[0].patches, net_by_year["year"].astype(str)):
        axes[0].text(bar.get_x()+bar.get_width()/2, bar.get_height()+1000,
                     event_names.get(yr,""), ha="center", fontsize=7,
                     color=SUBTEXT, rotation=15)

    axes[1].barh(lay_by_co.index[::-1], lay_by_co.values[::-1],
                 color=RED, alpha=0.8, edgecolor="none")
    axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[1].set_title("Most Layoffs During Recession Years (Top 10)", fontsize=10)
    axes[1].set_xlabel("Total Layoffs"); axes[1].grid(axis="x")

    embed(fig, tab_rec)

build_recession()

# ─────────────────────────────────────────────────────────────
# TAB 5 — MACRO CONTEXT  (fixed column names from original EDA bug)
# ─────────────────────────────────────────────────────────────
def build_macro():
    macro = df.groupby("year").agg(
        net_change=("net_change",             "sum"),
        gdp       =("gdp_growth_us_pct",      "first"),
        unemp     =("unemployment_rate_us_pct","first"),
        layoffs   =("layoffs",                "sum"),
    ).reset_index()

    fig, axes = plt.subplots(2, 2, figsize=(13, 7))
    fig.subplots_adjust(left=0.09, right=0.97, top=0.90, bottom=0.08, hspace=0.45, wspace=0.35)
    fig.suptitle("Macroeconomic Context vs Tech Employment (2001–2025)", fontsize=13)

    gdp_colors = [GREEN if v>=0 else RED for v in macro["gdp"]]
    axes[0,0].bar(macro["year"], macro["gdp"], color=gdp_colors, edgecolor="none")
    axes[0,0].axhline(0, color=SUBTEXT, linewidth=0.8)
    axes[0,0].set_title("US GDP Growth % Per Year", fontsize=10)
    axes[0,0].set_ylabel("GDP Growth %"); axes[0,0].grid(axis="y")

    axes[0,1].plot(macro["year"], macro["unemp"], color=YELLOW, linewidth=2.5, marker="o", markersize=5)
    axes[0,1].fill_between(macro["year"], macro["unemp"], alpha=0.15, color=YELLOW)
    axes[0,1].set_title("US Unemployment Rate % Over Time", fontsize=10)
    axes[0,1].set_ylabel("Unemployment %"); axes[0,1].grid(axis="y")

    sc_cols = [GREEN if v>=0 else RED for v in macro["net_change"]]
    axes[1,0].scatter(macro["gdp"], macro["net_change"], c=sc_cols, s=70, alpha=0.85)
    axes[1,0].axhline(0, color=SUBTEXT, linewidth=0.8, linestyle="--")
    axes[1,0].axvline(0, color=SUBTEXT, linewidth=0.8, linestyle="--")
    axes[1,0].set_title("GDP Growth % vs Net Workforce Change", fontsize=10)
    axes[1,0].set_xlabel("GDP Growth %"); axes[1,0].set_ylabel("Net Workforce Δ")
    axes[1,0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[1,0].grid()
    for _, row in macro.iterrows():
        if row["year"] in [2001,2008,2020,2023]:
            axes[1,0].annotate(str(int(row["year"])), (row["gdp"], row["net_change"]),
                               fontsize=7, color=RED, xytext=(4,4), textcoords="offset points")

    axes[1,1].scatter(macro["unemp"], macro["layoffs"], c=PURPLE, s=70, alpha=0.85)
    axes[1,1].set_title("Unemployment Rate % vs Total Layoffs", fontsize=10)
    axes[1,1].set_xlabel("Unemployment Rate %"); axes[1,1].set_ylabel("Total Layoffs")
    axes[1,1].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
    axes[1,1].grid()

    embed(fig, tab_macro)

build_macro()

# ─────────────────────────────────────────────────────────────
# TAB 6 — COMPANY DEEP-DIVE
# ─────────────────────────────────────────────────────────────
def build_company():
    ctrl = tk.Frame(tab_co, bg=CARD, pady=10)
    ctrl.pack(fill="x", padx=10, pady=(10,0))
    tk.Label(ctrl, text="Select Company:", font=("Helvetica",10,"bold"),
             bg=CARD, fg=TEXT).pack(side="left", padx=(15,6))
    co_var = tk.StringVar(value="Amazon")
    combo  = ttk.Combobox(ctrl, textvariable=co_var, values=COMPANIES,
                          state="readonly", width=20, font=("Helvetica",10))
    combo.pack(side="left")

    cf  = tk.Frame(tab_co, bg=BG)
    cf.pack(fill="both", expand=True, padx=10, pady=10)
    ref = [None]

    def update(event=None):
        sub = df[df["company"]==co_var.get()].sort_values("year")
        if ref[0]: ref[0].get_tk_widget().destroy()

        fig, axes = plt.subplots(2, 2, figsize=(13, 7))
        fig.subplots_adjust(left=0.08, right=0.97, top=0.90, bottom=0.08,
                            hspace=0.45, wspace=0.35)
        fig.suptitle(f"{co_var.get()}  —  Complete Profile", fontsize=13)

        axes[0,0].bar(sub["year"], sub["new_hires"], label="Hires",   color=GREEN, alpha=0.85)
        axes[0,0].bar(sub["year"], sub["layoffs"],   label="Layoffs", color=RED,   alpha=0.85)
        axes[0,0].set_title("Layoffs vs New Hires", fontsize=10)
        axes[0,0].legend(fontsize=8)
        axes[0,0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
        axes[0,0].grid(axis="y")

        nc_cols = [GREEN if v>=0 else RED for v in sub["net_change"]]
        axes[0,1].bar(sub["year"], sub["net_change"], color=nc_cols)
        axes[0,1].axhline(0, color=SUBTEXT, linewidth=0.8)
        axes[0,1].set_title("Net Workforce Change", fontsize=10)
        axes[0,1].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
        axes[0,1].grid(axis="y")

        axes[1,0].fill_between(sub["year"], sub["employees_end"], color=ACCENT, alpha=0.2)
        axes[1,0].plot(sub["year"], sub["employees_end"], color=ACCENT,
                       linewidth=2, marker="o", markersize=5)
        axes[1,0].set_title("Total Employees Over Time", fontsize=10)
        axes[1,0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_k))
        axes[1,0].grid(axis="y")

        axes[1,1].plot(sub["year"], sub["revenue_billions_usd"], color=YELLOW,
                       linewidth=2, marker="o", markersize=5)
        axes[1,1].fill_between(sub["year"], sub["revenue_billions_usd"],
                               alpha=0.15, color=YELLOW)
        axes[1,1].set_title("Revenue (Billions USD)", fontsize=10)
        axes[1,1].grid(axis="y")

        for ax in axes.flat:
            ax.set_xlabel("Year", fontsize=8)
            ax.tick_params(axis="x", rotation=30, labelsize=7)

        ref[0] = embed(fig, cf, ref)

    combo.bind("<<ComboboxSelected>>", update)
    update()

build_company()

# ─────────────────────────────────────────────────────────────
# TAB 7 — COMPARE TWO COMPANIES
# ─────────────────────────────────────────────────────────────
def build_compare():
    ctrl = tk.Frame(tab_cmp, bg=CARD, pady=10)
    ctrl.pack(fill="x", padx=10, pady=(10,0))

    def lbl(t): tk.Label(ctrl, text=t, font=("Helvetica",10,"bold"),
                          bg=CARD, fg=TEXT).pack(side="left", padx=(12,4))
    def mkcombo(var, default):
        c = ttk.Combobox(ctrl, textvariable=var, values=COMPANIES,
                         state="readonly", width=16, font=("Helvetica",10))
        c.set(default); c.pack(side="left", padx=4); return c

    lbl("Company A:"); co1 = tk.StringVar(); c1 = mkcombo(co1, "Amazon")
    lbl("vs  B:");     co2 = tk.StringVar(); c2 = mkcombo(co2, "Microsoft")

    metric_map = {"Layoffs":"layoffs","New Hires":"new_hires",
                  "Net Change":"net_change","Revenue ($B)":"revenue_billions_usd",
                  "Stock Δ%":"stock_price_change_pct",
                  "Total Employees":"employees_end"}
    lbl("Metric:"); met = tk.StringVar(value="Layoffs")
    mc = ttk.Combobox(ctrl, textvariable=met, values=list(metric_map.keys()),
                      state="readonly", width=18, font=("Helvetica",10))
    mc.pack(side="left", padx=4)

    cf  = tk.Frame(tab_cmp, bg=BG)
    cf.pack(fill="both", expand=True, padx=10, pady=10)
    ref = [None]

    def update(event=None):
        s1  = df[df["company"]==co1.get()].sort_values("year")
        s2  = df[df["company"]==co2.get()].sort_values("year")
        col = metric_map.get(met.get(), "layoffs")
        if ref[0]: ref[0].get_tk_widget().destroy()

        fig, ax = plt.subplots(figsize=(13, 5))
        fig.subplots_adjust(left=0.09, right=0.97, top=0.88, bottom=0.12)
        ax.plot(s1["year"], s1[col], color=ACCENT, linewidth=2.5,
                marker="o", markersize=6, label=co1.get())
        ax.plot(s2["year"], s2[col], color=YELLOW, linewidth=2.5,
                marker="s", markersize=6, label=co2.get())
        ax.fill_between(s1["year"], s1[col], alpha=0.08, color=ACCENT)
        ax.fill_between(s2["year"], s2[col], alpha=0.08, color=YELLOW)
        ax.axhline(0, color=SUBTEXT, linewidth=0.7, linestyle="--")
        ax.set_title(f"{co1.get()}  vs  {co2.get()}  —  {met.get()}", fontsize=13, pad=12)
        ax.set_xlabel("Year"); ax.legend(fontsize=11); ax.grid(axis="y")
        ref[0] = embed(fig, cf, ref)

    for w in [c1, c2, mc]: w.bind("<<ComboboxSelected>>", update)
    update()

build_compare()

# ─────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────
tk.Label(root,
         text="Data: Kaggle — Tech Hiring & Layoffs 2000–2025  |  Built with Python & Tkinter",
         font=("Helvetica", 8), bg=BG, fg=SUBTEXT).pack(pady=(0,6))

root.mainloop()
