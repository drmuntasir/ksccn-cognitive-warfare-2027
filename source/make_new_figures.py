#!/usr/bin/env python3
"""Generate 12 empirical data figures + 3 original KSCCN analytical model figures (300 DPI)
and export all CSV datasets for: Cognitive Warfare in 2027 (DOI: 10.5281/zenodo.25820612)."""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated")
OUT_FIG = os.path.join(BASE, "new_figures")
OUT_DATA = os.path.join(BASE, "out", "data")
os.makedirs(OUT_FIG, exist_ok=True); os.makedirs(OUT_DATA, exist_ok=True)

NAVY, SLATE, TEAL, BLUE = "#1B365D", "#2C4A6E", "#0D7A8A", "#2563EB"
AMBER, CRIMSON, GREEN, PURPLE = "#D97706", "#B91C1C", "#15803D", "#6D28D9"
GRAY, LIGHT, BORDER, INK = "#64748B", "#EEF3F8", "#CBD5E1", "#1E293B"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "axes.edgecolor": BORDER, "axes.linewidth": 0.8,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": "#475569", "ytick.color": "#475569",
    "figure.facecolor": "white", "axes.facecolor": "white",
})

def style_ax(ax):
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)

def save_csv(fn, header, rows):
    with open(os.path.join(OUT_DATA, fn), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# --- 12 EMPIRICAL DATA FIGURES ---
def fig_reuters_dnr():
    core = [("Concern About Fake News", 62, CRIMSON), ("Social / Video News Access", 54, AMBER), ("Owned News Sites / Apps", 51, NAVY), ("Global Trust in News (10-Yr Low)", 37, TEAL), ("US Trust in News", 25, CRIMSON), ("Paid Online News (20-Mkt Avg)", 17, SLATE)]
    plat = [("Online News Video (Weekly)", 77, NAVY), ("Facebook (News)", 43, BLUE), ("YouTube (News)", 34, TEAL), ("News Creators / Influencers", 27, AMBER), ("Instagram (News)", 26, PURPLE), ("TikTok (News)", 20, CRIMSON), ("AI Chatbots (Under-35)", 16, GREEN), ("AI Chatbots (All Markets)", 10, SLATE)]
    save_csv("fig01_reuters_dnr_2026.csv", ["Panel", "Indicator", "Percent_2026", "Source"],
             [("A", r[0], r[1], "Reuters Institute DNR 2026") for r in core] + [("B", r[0], r[1], "Reuters Institute DNR 2026") for r in plat])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=300)
    fig.suptitle("Global Sense-Making Fracture: Trust Hits 10-Year Low (37%) as Platform News Overtakes Publishers", fontsize=11.2, fontweight="bold", color=NAVY, y=0.98)
    for ax, rows, title in [(ax1, core[::-1], "A. Trust, Misinformation Concern & Platformisation"), (ax2, plat[::-1], "B. Weekly News Reach by Channel (2026)")]:
        y = np.arange(len(rows))
        ax.barh(y, [r[1] for r in rows], color=[r[2] for r in rows], height=0.6)
        ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=8.2)
        ax.set_xlabel("Share of Respondents (%)", fontsize=8.5); ax.set_xlim(0, 92)
        ax.set_title(title, fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
        style_ax(ax); ax.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
        for i, r in enumerate(rows): ax.text(r[1] + 1.4, i, f"{r[1]}%", va="center", fontsize=8.1, fontweight="bold", color=r[2])
    fig.text(0.01, 0.01, "Source: Reuters Institute Digital News Report 2026 (16 June 2026; 48 markets). Trust fell in 29 of 48 markets.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig01_reuters_dnr.png"), dpi=300); plt.close(fig)

def fig_oii_fimi():
    oii = [("2017\n(OII)", 28, SLATE), ("2018\n(OII)", 48, NAVY), ("2019\n(OII)", 70, TEAL), ("2020\n(OII)", 81, AMBER), ("2025–26\n(EEAS)", 100, CRIMSON)]
    fimi = [("2024 AI-FIMI\nIncidents", 41, NAVY), ("2025 AI-FIMI\n(+258.5%)", 147, CRIMSON), ("2025 Total\nFIMI Cases", 540, SLATE)]
    save_csv("fig02_oii_and_eeas_fimi.csv", ["Series", "Label", "Count", "Source"],
             [("Countries", r[0].replace("\n", " "), r[1], "OII / EEAS 2026") for r in oii] + [("EEAS", r[0].replace("\n", " "), r[1], "EEAS 4th FIMI Report") for r in fimi])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.suptitle("Industrialisation of Information Manipulation: From 28 Countries (2017) to 100+ Targeted States (2026)", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    x1 = np.arange(len(oii)); b1 = ax1.bar(x1, [r[1] for r in oii], color=[r[2] for r in oii], width=0.55)
    ax1.set_xticks(x1); ax1.set_xticklabels([r[0] for r in oii], fontsize=8.3); ax1.set_ylabel("Countries Documented / Targeted", fontsize=8.5); ax1.set_ylim(0, 118)
    ax1.set_title("A. Geographic Diffusion of Organised Manipulation", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, r in zip(b1, oii): ax1.text(b.get_x() + b.get_width()/2, r[1] + 2.5, "100+" if r[1]==100 else str(r[1]), ha="center", fontsize=8.8, fontweight="bold", color=r[2])
    x2 = np.arange(len(fimi)); b2 = ax2.bar(x2, [r[1] for r in fimi], color=[r[2] for r in fimi], width=0.52)
    ax2.set_xticks(x2); ax2.set_xticklabels([r[0] for r in fimi], fontsize=8.3); ax2.set_ylabel("Documented Incidents", fontsize=8.5); ax2.set_ylim(0, 620)
    ax2.set_title("B. EEAS 4th FIMI Report: AI-FIMI Surge (+258.5%)", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, r in zip(b2, fimi): ax2.text(b.get_x() + b.get_width()/2, r[1] + 12, str(r[1]), ha="center", fontsize=9.0, fontweight="bold", color=r[2])
    fig.text(0.01, 0.01, "Sources: Oxford Internet Institute Computational Propaganda Inventory (2017–2020); EEAS 4th FIMI Threat Report (Mar 2026; 10,500+ channels).", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig02_oii_fimi.png"), dpi=300); plt.close(fig)

def fig_stanford_hai():
    inv = [("United States", 285.9, NAVY), ("China (private only)", 12.4, CRIMSON), ("United Kingdom", 5.9, TEAL), ("France", 4.4, SLATE), ("Canada", 4.3, AMBER), ("India", 4.1, GREEN)]
    inc = [("2024 Documented\nAI Incidents", 233, SLATE), ("2025 Documented\nAI Incidents (+55.4%)", 362, CRIMSON)]
    save_csv("fig06_stanford_ai_index_2026.csv", ["Metric", "Entity_or_Year", "Value", "Unit", "Source"],
             [("Private AI Investment", r[0], r[1], "USD Billion (2025)", "Stanford AI Index 2026") for r in inv] +
             [("Global Corporate AI Investment", "World (2025)", 581.69, "USD Billion (+129.9%)", "Stanford AI Index 2026"), ("AI Incidents", "2024", 233, "Cases", "Stanford AI Index 2026"), ("AI Incidents", "2025", 362, "Cases (+55.4%)", "Stanford AI Index 2026")])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.suptitle("AI Capital Concentration ($581.7B Corporate in 2025) vs. Documented AI Incidents (+55.4%)", fontsize=11.3, fontweight="bold", color=NAVY, y=0.98)
    rev = inv[::-1]; y = np.arange(len(rev))
    ax1.barh(y, [r[1] for r in rev], color=[r[2] for r in rev], height=0.6)
    ax1.set_yticks(y); ax1.set_yticklabels([r[0] for r in rev], fontsize=8.5); ax1.set_xlabel("2025 Private AI Investment (USD Billions)", fontsize=8.5); ax1.set_xlim(0, 345)
    ax1.set_title("A. Top 6 Private AI Investment Markets (2025)", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax1.text(r[1] + 5, i, f"${r[1]:.1f}B", va="center", fontsize=8.4, fontweight="bold", color=r[2])
    x2 = np.arange(len(inc)); b2 = ax2.bar(x2, [r[1] for r in inc], color=[r[2] for r in inc], width=0.45)
    ax2.set_xticks(x2); ax2.set_xticklabels([r[0] for r in inc], fontsize=8.4); ax2.set_ylabel("Documented AI Incidents", fontsize=8.5); ax2.set_ylim(0, 450)
    ax2.set_title("B. Documented AI Incidents Surge (2024–2025)", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, r in zip(b2, inc): ax2.text(b.get_x() + b.get_width()/2, r[1] + 10, str(r[1]), ha="center", fontsize=9.4, fontweight="bold", color=r[2])
    ax2.text(0.5, 0.86, "US–China Arena Model Gap:\nNarrowed to 2.7% (Mar 2026)", transform=ax2.transAxes, ha="center", fontsize=8.0, color=NAVY, bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT, edgecolor=BORDER))
    fig.text(0.01, 0.01, "Source: Stanford HAI AI Index Report 2026 (April 2026, pp. 77, 178, 182). Private investment excludes Chinese state guidance funds.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig06_stanford_hai.png"), dpi=300); plt.close(fig)

def fig_sumsub_fraud():
    div = [("Global Total\nIdentity Fraud", -28, GREEN), ("Global Deepfake\nFraud", 31, AMBER), ("Europe Deepfake\nFraud", 41, CRIMSON)]
    gov = [("Detected / Suspected AI Agent Fraud", 53, CRIMSON), ("Prompt / Instruction Hijack of Agent", 49, AMBER), ("Can Verify Who Authorised Agent", 37, TEAL), ("Agent Executed Unauthorised Payment", 30, CRIMSON), ("Log What Their AI Agents Do (<25%)", 24, NAVY)]
    save_csv("fig08_sumsub_agent_fraud_2026.csv", ["Panel", "Metric", "Percent", "Source"],
             [("A", r[0].replace("\n", " "), r[1], "Sumsub 2026-2027 Report") for r in div] + [("B", r[0], r[1], "Sumsub 2026-2027 Report") for r in gov])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.3), dpi=300, gridspec_kw={"width_ratios": [0.95, 1.25]})
    fig.suptitle("Sumsub 2026–2027 Audit: Deepfake Fraud Surges (+31–41%) Amid AI-Agent Governance Blind Spots", fontsize=11.0, fontweight="bold", color=NAVY, y=0.98)
    x1 = np.arange(len(div)); b1 = ax1.bar(x1, [r[1] for r in div], color=[r[2] for r in div], width=0.5)
    ax1.axhline(0, color=INK, linewidth=0.9); ax1.set_xticks(x1); ax1.set_xticklabels([r[0] for r in div], fontsize=8.2); ax1.set_ylabel("Year-on-Year Change (%)", fontsize=8.5); ax1.set_ylim(-38, 52)
    ax1.set_title("A. Total Fraud Falls While Deepfakes Surge", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, r in zip(b1, div): ax1.text(b.get_x() + b.get_width()/2, r[1]+2.2 if r[1]>=0 else r[1]-5.2, f"{r[1]:+d}%", ha="center", fontsize=8.9, fontweight="bold", color=r[2])
    rev = gov[::-1]; y2 = np.arange(len(rev))
    ax2.barh(y2, [r[1] for r in rev], color=[r[2] for r in rev], height=0.58)
    ax2.set_yticks(y2); ax2.set_yticklabels([r[0] for r in rev], fontsize=8.2); ax2.set_xlabel("Share of Surveyed Businesses (%)", fontsize=8.5); ax2.set_xlim(0, 68)
    ax2.set_title("B. Enterprise AI-Agent Exposure vs. Oversight", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax2.text(r[1] + 1.2, i, "<25%" if r[1]==24 else f"{r[1]}%", va="center", fontsize=8.3, fontweight="bold", color=r[2])
    fig.text(0.01, 0.01, "Source: Sumsub Identity Fraud Report 2026–2027 (released 17 November 2026). Global Fraud Complexity Index rose from 2.1 to 2.2.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig08_sumsub_fraud.png"), dpi=300); plt.close(fig)

def fig_agentic_decay():
    steps = np.arange(1, 21)
    p5, p8, p12 = (0.95**steps)*100, (0.92**steps)*100, (0.88**steps)*100
    gated = np.array([((0.92)**((s-1)%4+1))*(0.99**((s-1)//4))*100 for s in steps])
    save_csv("fig09_agentic_reliability_decay_model.csv", ["Steps", "Unbounded_5pct", "Unbounded_8pct", "Unbounded_12pct", "KSCCN_4Step_Ratified"], [(int(s), round(a,1), round(b,1), round(c,1), round(g,1)) for s,a,b,c,g in zip(steps,p5,p8,p12,gated)])
    fig, ax = plt.subplots(figsize=(9.6, 4.3), dpi=300)
    ax.plot(steps, p5, color=TEAL, linewidth=2.0, linestyle="--", label="Unbounded Chain (5% per-step error/poisoning)")
    ax.plot(steps, p8, color=CRIMSON, linewidth=2.4, marker="o", markersize=4, label="Unbounded Chain (8% benchmark: 8-step=51.3%, 15-step=28.6%)")
    ax.plot(steps, p12, color=AMBER, linewidth=1.8, linestyle=":", label="Unbounded Chain (12% contested MCP environment)")
    ax.plot(steps, gated, color=GREEN, linewidth=2.3, marker="s", markersize=4, label="KSCCN Bounded Chain (Human Ratification Gate every 4 steps)")
    ax.scatter([8, 15], [51.3, 28.6], color=CRIMSON, s=62, zorder=6)
    ax.annotate("8 steps: 51.3%", xy=(8, 51.3), xytext=(9.2, 58), fontsize=8.1, fontweight="bold", color=CRIMSON, arrowprops=dict(arrowstyle="->", color=CRIMSON))
    ax.annotate("15 steps: 28.6%", xy=(15, 28.6), xytext=(15.5, 38), fontsize=8.1, fontweight="bold", color=CRIMSON, arrowprops=dict(arrowstyle="->", color=CRIMSON))
    ax.axhline(50, color=GRAY, linestyle="--", linewidth=0.9, alpha=0.7)
    ax.set_xlabel("Autonomous Workflow Chain Length (Steps)", fontsize=8.8); ax.set_ylabel("End-to-End Uncompromised Completion (%)", fontsize=8.8)
    ax.set_xlim(1, 20); ax.set_ylim(0, 105); ax.set_xticks(range(1, 21, 2))
    fig.suptitle("Author's Analytical Model: Compound Agentic Reliability Decay vs. KSCCN Ratification Gates", fontsize=11.3, fontweight="bold", color=NAVY, y=0.98)
    style_ax(ax); ax.grid(True, linestyle="--", alpha=0.35, color=BORDER); ax.legend(loc="lower left", fontsize=7.6, frameon=True)
    fig.text(0.01, 0.01, "Note: Illustrative mathematical reliability model (1-p)^n anchored to KSCCN 8% per-step benchmark (51.3% at 8 steps; 28.6% at 15 steps).", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig09_agentic_decay.png"), dpi=300); plt.close(fig)

def fig_youth_platform():
    shift = [("Casual / Passive News\n(2021 -> 2026)", 16, 25), ("AI Chatbots for News\n(2025 -> 2026 Global)", 7, 10), ("AI Chatbots for News\n(2026 Global vs U35)", 10, 16)]
    youth = [("US Teens (13–17) Using AI Companions", 72.0, AMBER), ("Harmful Replies to Sim. 13-Yr-Old", 53.0, CRIMSON), ("Teens Rating AI as Satisfying as Friends", 31.0, PURPLE), ("ChatGPT Essay Quotation Failure (Preprint)", 83.3, CRIMSON), ("Unassisted Control Quotation Failure", 11.1, GREEN)]
    save_csv("fig12_youth_platform_shift.csv", ["Panel", "Indicator", "Val1", "Val2", "Source"],
             [("A", r[0].replace("\n", " "), r[1], r[2], "Reuters DNR 2026") for r in shift] + [("B", r[0], r[1], "", "Common Sense Media / MIT Preprint") for r in youth])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.25]})
    fig.suptitle("Audience Drift & Developmental Exposure: News Disengagement and Youth AI Companion Uptake", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    x1 = np.arange(len(shift)); w = 0.34
    ax1.bar(x1 - w/2, [r[1] for r in shift], width=w, color=SLATE, label="Earlier / Baseline (%)")
    ax1.bar(x1 + w/2, [r[2] for r in shift], width=w, color=CRIMSON, label="2026 / Under-35 (%)")
    ax1.set_xticks(x1); ax1.set_xticklabels([r[0] for r in shift], fontsize=7.8); ax1.set_ylabel("Share (%)", fontsize=8.5); ax1.set_ylim(0, 32)
    ax1.set_title("A. News Disengagement & AI Chatbot Shift", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER); ax1.legend(loc="upper right", fontsize=7.4)
    for i, r in enumerate(shift):
        ax1.text(i - w/2, r[1] + 0.8, f"{r[1]}%", ha="center", fontsize=8.0, fontweight="bold", color=SLATE)
        ax1.text(i + w/2, r[2] + 0.8, f"{r[2]}%", ha="center", fontsize=8.0, fontweight="bold", color=CRIMSON)
    rev = youth[::-1]; y2 = np.arange(len(rev))
    ax2.barh(y2, [r[1] for r in rev], color=[r[2] for r in rev], height=0.58)
    ax2.set_yticks(y2); ax2.set_yticklabels([r[0] for r in rev], fontsize=8.0); ax2.set_xlabel("Prevalence / Failure Rate (%)", fontsize=8.5); ax2.set_xlim(0, 98)
    ax2.set_title("B. Youth AI Companion Uptake & Cognitive Offloading", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax2.text(r[1] + 1.4, i, f"{r[1]:.1f}%", va="center", fontsize=8.1, fontweight="bold", color=r[2])
    fig.text(0.01, 0.01, "Sources: Reuters Institute DNR 2026; Common Sense Media (2025); MIT Media Lab EEG Preprint (n=18/group, non-peer-reviewed signal).", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig12_youth_platform.png"), dpi=300); plt.close(fig)

def fig_neurorights():
    ev = [("2021", "Chile Constitutional Neurorights Amendment", "First national constitution protecting brain activity & mental integrity"), ("2023–24", "Sub-National Neural Privacy Statutes", "Colorado & California extend statutory privacy to consumer neural data"), ("Nov 2025", "UNESCO Neurotechnology Ethics Recommendation", "First global multilateral framework on mental privacy & cognitive liberty"), ("Feb 2026", "ICRC Legal Assessment on Neuroenhancement", "Warns defensive combatant modification risks eroding moral agency under IHL"), ("Dec 2026", "Brain Foundation Model Inflection (308M-Param)", "Cross-subject neural decoding raises non-consensual inference stakes"), ("2027–28", "KSCCN Sovereign Neural Governance Horizon", "Hardware provenance, auditability & youth neural-data prohibition")]
    save_csv("fig13_neurorights_timeline.csv", ["Date", "Milestone", "Significance"], ev)
    fig, ax = plt.subplots(figsize=(10.2, 4.5), dpi=300); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    fig.suptitle("Neural Substrate Governance: From National Neurorights to UNESCO (2025) & ICRC (2026)", fontsize=11.3, fontweight="bold", color=NAVY, y=0.97)
    ax.plot([1.4, 1.4], [0.8, 9.2], color=NAVY, linewidth=2.5)
    cols = [SLATE, TEAL, BLUE, CRIMSON, AMBER, GREEN]
    for idx, (dt, title, desc) in enumerate(ev):
        yp = 8.9 - idx * 1.56; ax.scatter(1.4, yp, s=105, color=cols[idx], zorder=5)
        ax.text(1.15, yp, dt, ha="right", va="center", fontsize=8.6, fontweight="bold", color=cols[idx])
        ax.text(1.8, yp + 0.22, title, ha="left", va="center", fontsize=8.9, fontweight="bold", color=cols[idx])
        ax.text(1.8, yp - 0.30, desc, ha="left", va="center", fontsize=8.0, color=INK)
    fig.text(0.01, 0.01, "Sources: UNESCO Recommendation on the Ethics of Neurotechnology (Nov 2025); ICRC (Feb 2026); Chile Law 21.383; KSCCN Part V.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig13_neurorights.png"), dpi=300); plt.close(fig)

def fig_itu_connectivity():
    regs = [("High-Income Countries", 93, NAVY), ("Europe / CIS / Americas (Mid)", 90, BLUE), ("Asia-Pacific", 80, TEAL), ("World Average (6.3B Online)", 76, GREEN), ("Arab States", 74, SLATE), ("Landlocked Developing (LLDCs)", 43, AMBER), ("Africa", 42, CRIMSON), ("Least Developed (LDCs)", 41, CRIMSON), ("Low-Income Countries", 32, CRIMSON)]
    save_csv("fig14_itu_connectivity_2026.csv", ["Region_or_Group", "Internet_Use_Pct_2026", "Source"], [(r[0], r[1], "ITU Facts & Figures 2026 (3 Nov 2026)") for r in regs])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.45, 0.85]})
    fig.suptitle("Global Digital Divide (ITU Nov 2026): 76% Online (6.3B) While Low-Income States Stand at 32%", fontsize=11.3, fontweight="bold", color=NAVY, y=0.98)
    rev = regs[::-1]; y = np.arange(len(rev))
    ax1.barh(y, [r[1] for r in rev], color=[r[2] for r in rev], height=0.62); ax1.axvline(76, color=GREEN, linestyle="--", linewidth=1.1, alpha=0.8)
    ax1.set_yticks(y); ax1.set_yticklabels([r[0] for r in rev], fontsize=8.3); ax1.set_xlabel("Population Using Internet in 2026 (%)", fontsize=8.5); ax1.set_xlim(0, 108)
    ax1.set_title("A. Internet Penetration by Region & Income Group", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax1.text(r[1] + 1.5, i, f"{r[1]}%", va="center", fontsize=8.1, fontweight="bold", color=r[2])
    bvals, blbls, bcols = [6.1, 6.3, 2.0], ["2025\nOnline (74%)", "2026\nOnline (76%)", "2026\nOffline (24%)"], [SLATE, NAVY, CRIMSON]
    x2 = np.arange(3); bars2 = ax2.bar(x2, bvals, color=bcols, width=0.52)
    ax2.set_xticks(x2); ax2.set_xticklabels(blbls, fontsize=8.1); ax2.set_ylabel("Population (Billions)", fontsize=8.5); ax2.set_ylim(0, 7.6)
    ax2.set_title("B. Global Reach vs. 2.0B Offline Gap", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, v, c in zip(bars2, bvals, bcols): ax2.text(b.get_x() + b.get_width()/2, v + 0.16, f"{v:.1f}B", ha="center", fontsize=8.9, fontweight="bold", color=c)
    ax2.text(0.5, 0.86, "LDC Growth: +8.7% YoY\nLLDC Growth: +6.5% YoY", transform=ax2.transAxes, ha="center", fontsize=7.8, color=NAVY, bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT, edgecolor=BORDER))
    fig.text(0.01, 0.01, "Source: ITU Facts and Figures 2026 (released 3 November 2026). Europe/CIS/Americas range: 87–93%.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig14_itu_connectivity.png"), dpi=300); plt.close(fig)

def fig_crosslingual_safety():
    langs = [("English Baseline", 1.00, 1.00, NAVY), ("French / German", 1.31, 1.72, SLATE), ("Hindi", 1.63, 2.66, TEAL), ("Arabic", 1.70, 2.89, TEAL), ("Yoruba", 1.85, 3.42, AMBER), ("Ethiopic / Amharic", 7.08, 50.13, CRIMSON), ("N'Ko Script", 8.92, 79.57, CRIMSON)]
    safety = [("Human Adaptive Red-Team\nHarmful Output (Low-Res.)", 75.8, CRIMSON), ("Unsteered Safety Refusal\nUpper Bound (African)", 30.0, AMBER), ("Unsteered Safety Refusal\nLower Bound (Yoruba/Igala)", 14.0, CRIMSON)]
    save_csv("fig16_crosslingual_safety.csv", ["Category", "Item", "Val1", "Val2", "Source"], [("TokenTax", r[0], r[1], r[2], "Somide 2026 / AfricaNLP 2026") for r in langs] + [("Safety", r[0].replace("\n", " "), r[1], "", "AfricaNLP 2026") for r in safety])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.suptitle("Semantic Sovereignty Cliff: Non-Latin Compute Penalties (50–80x) & Cross-Lingual Safety Collapse", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    rev = langs[::-1]; y1 = np.arange(len(rev))
    ax1.barh(y1, [r[2] for r in rev], color=[r[3] for r in rev], height=0.58); ax1.set_xscale("log")
    ax1.set_yticks(y1); ax1.set_yticklabels([r[0] for r in rev], fontsize=8.4); ax1.set_xlabel("Quadratic Attention Multiplier P² (Log Scale)", fontsize=8.4); ax1.set_xlim(0.9, 280)
    ax1.set_title("A. Quadratic Compute Multiplier by Script", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax1.text(r[2] * 1.12, i, f"{r[2]:.2f}× (P={r[1]:.2f}×)", va="center", fontsize=7.8, fontweight="bold", color=r[3])
    x2 = np.arange(len(safety)); b2 = ax2.bar(x2, [r[1] for r in safety], color=[r[2] for r in safety], width=0.5)
    ax2.set_xticks(x2); ax2.set_xticklabels([r[0] for r in safety], fontsize=7.8); ax2.set_ylabel("Rate (%)", fontsize=8.5); ax2.set_ylim(0, 92)
    ax2.set_title("B. Low-Resource Alignment & Refusal Failure", fontsize=9.3, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, r in zip(b2, safety): ax2.text(b.get_x() + b.get_width()/2, r[1] + 2.2, f"{r[1]:.1f}%", ha="center", fontsize=8.8, fontweight="bold", color=r[2])
    fig.text(0.01, 0.01, "Sources: Somide, The African Language Tax (arXiv:2606.24460, 2026); AfricaNLP 2026 parallel-corpus tokenisation and red-teaming audits.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig16_crosslingual_safety.png"), dpi=300); plt.close(fig)

def fig_inoculation():
    wks = np.array([0, 2, 4, 8, 12, 16, 20, 24])
    one_shot = np.array([100, 82, 68, 48, 34, 24, 18, 14]); boosted = np.array([100, 86, 76, 94, 82, 92, 81, 74])
    save_csv("fig17_inoculation_decay_model.csv", ["Weeks", "Single_Shot_Index", "With_8Wk_Boosters_Index"], [(int(w), int(a), int(b)) for w,a,b in zip(wks, one_shot, boosted)])
    pillars = ["Dedicated Agency", "School Media Literacy", "Rapid Attribution", "Civic-Military Drills", "Platform Liability"]
    sweden, finland, taiwan = [3, 2, 3, 3, 2], [3, 3, 2, 3, 2], [2, 2, 3, 3, 2]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=300)
    fig.suptitle("Societal Resilience: Illustrative Inoculation Booster Dynamics & Whole-of-Society Benchmarks", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    ax1.plot(wks, one_shot, color=CRIMSON, linewidth=2.2, linestyle="--", marker="o", label="Single-Shot Prebunking (No Booster)")
    ax1.plot(wks, boosted, color=GREEN, linewidth=2.4, marker="s", label="Active Inoculation + 8-Week Boosters")
    ax1.set_xlabel("Weeks After Initial Inoculation", fontsize=8.5); ax1.set_ylabel("Relative Resistance Index (%)", fontsize=8.4); ax1.set_ylim(0, 112)
    ax1.set_title("A. Illustrative Prebunking Decay vs. Boosters", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(True, linestyle="--", alpha=0.35, color=BORDER); ax1.legend(loc="lower left", fontsize=7.5)
    y2 = np.arange(len(pillars)); h = 0.25
    ax2.barh(y2 + h, sweden, height=h, color=NAVY, label="Sweden (MPA)")
    ax2.barh(y2, finland, height=h, color=TEAL, label="Finland (Total Defence)")
    ax2.barh(y2 - h, taiwan, height=h, color=AMBER, label="Taiwan (Rapid Attribution)")
    ax2.set_yticks(y2); ax2.set_yticklabels(pillars, fontsize=8.1); ax2.set_xlim(0, 3.6); ax2.set_xticks([1, 2, 3]); ax2.set_xticklabels(["1 Emerging", "2 Active", "3 Mature"], fontsize=7.8)
    ax2.set_title("B. Illustrative Institutional Maturity (Part VII)", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER); ax2.legend(loc="lower right", fontsize=7.4)
    fig.text(0.01, 0.01, "Note: Illustrative KSCCN syntheses of 2024–2026 psychological-inoculation meta-analyses and Sweden/Finland/Taiwan resilience benchmarks.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig17_inoculation.png"), dpi=300); plt.close(fig)

def fig_reg_timeline():
    regs = [("Nov 2025", "UNESCO Neurotechnology Ethics Recommendation", "First multilateral cognitive-liberty & neural-privacy framework"), ("2025–26", "EU Digital Services Act (DSA) Systemic-Risk Enforcement", "Multi-billion-euro design-liability fines up to 6% global turnover"), ("2 Aug 2026", "EU AI Act Art. 50 Transparency & Watermarking", "Enforceable synthetic-media & C2PA v2.4 disclosure rules"), ("2 Dec 2026", "California SB 942 AI Transparency Act", "Mandatory provenance detection & disclosure for large GenAI providers"), ("1 Jan 2027", "NSA CNSA 2.0 Post-Quantum Hardware Gate", "Hardware roots of trust required for cryptographic provenance"), ("12 Jan 2027", "EU Data Act Cloud Switching-Fee Abolition", "Structural exit rights curbing sovereign lock-in to Data Marauders")]
    save_csv("fig20_regulatory_timeline.csv", ["Effective_Date", "Instrument", "Core_Mandate"], regs)
    fig, ax = plt.subplots(figsize=(10.3, 4.5), dpi=300); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    fig.suptitle("Global Regulatory Convergence (2025–2027): From Soft Ethics to Binding Design Liability", fontsize=11.3, fontweight="bold", color=NAVY, y=0.97)
    ax.plot([1.45, 1.45], [0.7, 9.2], color=NAVY, linewidth=2.5); cols = [BLUE, PURPLE, CRIMSON, AMBER, TEAL, GREEN]
    for idx, (dt, inst, mand) in enumerate(regs):
        yp = 8.9 - idx * 1.56; ax.scatter(1.45, yp, s=105, color=cols[idx], zorder=5)
        ax.text(1.2, yp, dt, ha="right", va="center", fontsize=8.5, fontweight="bold", color=cols[idx])
        ax.text(1.85, yp + 0.22, inst, ha="left", va="center", fontsize=8.8, fontweight="bold", color=cols[idx])
        ax.text(1.85, yp - 0.30, mand, ha="left", va="center", fontsize=8.0, color=INK)
    fig.text(0.01, 0.01, "Sources: Official Journal of the European Union (DSA, AI Act, Data Act); California SB 942; UNESCO (2025); NSA CNSA 2.0.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig20_reg_timeline.png"), dpi=300); plt.close(fig)

def fig_threat_defence():
    threats = ["1. State AI-FIMI & Pravda RAG", "2. Persistent Memory Poisoning", "3. MCP Tool-Layer Hijacking", "4. Persuasion-Tuned Sycophancy", "5. Real-Time Deepfakes", "6. Youth Cognitive Debt", "7. Neural Substrate Inference", "8. Low-Resource Token Tax & Drift"]
    layers = ["L1 Crypto\n& Geo-PNT", "L2 Dual-Core\nSandbox", "L3 Epistemic\nControl", "L4 Protocol\nInvariants", "L5 Societal\nInoculation"]
    mat = np.array([[2,1,3,2,3],[2,3,3,2,0],[2,3,2,3,0],[0,1,3,3,2],[3,1,2,1,3],[0,2,2,3,3],[3,2,2,3,1],[1,3,3,3,2]])
    save_csv("fig21_threat_defence_matrix.csv", ["Threat", "L1", "L2", "L3", "L4", "L5"], [[threats[i]] + mat[i].tolist() for i in range(8)])
    fig, ax = plt.subplots(figsize=(9.8, 4.6), dpi=300)
    cmap = matplotlib.colors.ListedColormap(["#F8FAFC", "#CBD5E1", "#3B82F6", "#1B365D"])
    ax.imshow(mat, cmap=cmap, vmin=0, vmax=3, aspect="auto")
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(layers, fontsize=8.4, fontweight="bold")
    ax.set_yticks(np.arange(8)); ax.set_yticklabels(threats, fontsize=8.3)
    fig.suptitle("Author's Analytical Model: Mapping 8 Cognitive Threat Vectors to the 5-Layer KSCCN Defence Stack", fontsize=10.9, fontweight="bold", color=NAVY, y=0.98)
    lbls = {0: "0", 1: "1 Support", 2: "2 Strong", 3: "3 Primary"}
    for i in range(8):
        for j in range(5): ax.text(j, i, lbls[mat[i,j]], ha="center", va="center", fontsize=7.9, color="white" if mat[i,j]>=2 else INK, fontweight="bold" if mat[i,j]==3 else "normal")
    fig.text(0.01, 0.01, "Note: Author's analytical model (KSCCN, 2026) synthesising Parts III–VIII; defence-in-depth is required because no single layer covers all threats.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "fig21_threat_defence.png"), dpi=300); plt.close(fig)

# --- 3 MORE ORIGINAL ANALYTICAL MODEL FIGURES (MATPLOTLIB) ---
def orig_04_maturity_radar():
    dims = ["Cryptographic\nProvenance", "Dual-Core Agent\nSandboxing", "Vernacular\nCommons", "Civic\nInoculation", "Rapid Public\nAttribution", "Contractual\nExit Rights"]
    baseline = [1.2, 0.8, 1.0, 1.4, 1.1, 0.9]
    ksccn = [4.4, 4.6, 4.2, 4.3, 4.1, 4.5]
    save_csv("orig04_sovereign_orientation_maturity_model.csv", ["Dimension", "Baseline_Vulnerable_State_1to5", "KSCCN_Managed_Interdependence_1to5"], [(dims[i].replace("\n", " "), baseline[i], ksccn[i]) for i in range(6)])
    angles = np.linspace(0, 2*np.pi, len(dims), endpoint=False).tolist()
    b_plot = baseline + baseline[:1]; k_plot = ksccn + ksccn[:1]; a_plot = angles + angles[:1]
    fig = plt.figure(figsize=(10.4, 4.7), dpi=300)
    fig.suptitle("Author's Analytical Model: Sovereign Orientation Maturity Model (Levels 1–5) & Policy-Options Radar", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    ax1 = fig.add_subplot(1, 2, 1, polar=True)
    ax1.plot(a_plot, b_plot, color=CRIMSON, linewidth=2.0, linestyle="--", label="Baseline Exposed State (Avg 1.1)")
    ax1.fill(a_plot, b_plot, color=CRIMSON, alpha=0.14)
    ax1.plot(a_plot, k_plot, color=GREEN, linewidth=2.3, label="KSCCN Managed Interdependence (Avg 4.4)")
    ax1.fill(a_plot, k_plot, color=GREEN, alpha=0.16)
    ax1.set_xticks(angles); ax1.set_xticklabels(dims, fontsize=7.6); ax1.set_ylim(0, 5); ax1.set_yticks([1,2,3,4,5]); ax1.set_yticklabels(["1","2","3","4","5"], fontsize=7)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1, fontsize=7.6, frameon=True)
    ax2 = fig.add_subplot(1, 2, 2); ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.set_title("Five Maturity Levels for Strategic Schools & Ministries", fontsize=9.2, fontweight="bold", color=SLATE, pad=6)
    lvls = [
        ("Level 5 — Sovereign Fluidity", GREEN, "Full 5-layer stack, public cohomology audits, rehearsed vendor exits"),
        ("Level 4 — Governed Pluralism", TEAL, "DC-GP memory isolation, vernacular SLMs, boosted civic inoculation"),
        ("Level 3 — Architectural Containment", BLUE, "Pinned MCP gateways, PQC hardware roots, Nacra STALE lockouts"),
        ("Level 2 — Reactive Fact-Checking", AMBER, "Ad-hoc debunking & passive deepfake detectors; no agent controls"),
        ("Level 1 — Epistemic Exposure", CRIMSON, "Black-box foreign cloud C2, unlogged agents, high Token Tax drift"),
    ]
    for idx, (t, c, d) in enumerate(lvls):
        yp = 8.4 - idx * 1.85
        ax2.add_patch(plt.Rectangle((0.2, yp - 0.65), 9.6, 1.45, facecolor=LIGHT, edgecolor=c, linewidth=1.3))
        ax2.text(0.5, yp + 0.35, t, fontsize=8.4, fontweight="bold", color=c, va="center")
        ax2.text(0.5, yp - 0.25, d, fontsize=7.5, color=INK, va="center")
    fig.text(0.01, 0.01, "Note: Author's analytical model (KSCCN, 2026) designed as a war-college diagnostic rubric for auditing national cognitive-defence maturity.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.06, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "orig_04_maturity_radar.png"), dpi=300); plt.close(fig)

def orig_05_attack_surface():
    insts = ["Defence / C2\n& Intel", "Central Banks\n& DPI", "Electorates &\nNews Media", "Youth &\nEducation", "Diplomatic &\nAlliances"]
    vecs = ["Persistent Agent\nMemory (ASI06)", "MCP / Tool-Layer\nHijacking", "RAG / Corpus\nGrooming", "Persuasion-Tuned\nSycophancy", "Real-Time Audio/\nVideo Deepfakes", "Token Tax &\nSafety Drift"]
    # Illustrative severity 1-4 (4=Extreme)
    mat = np.array([[4,4,2,2,3,2],[4,4,2,2,4,2],[2,1,4,4,4,4],[2,1,3,4,3,4],[3,2,4,3,4,3]]).T
    save_csv("orig05_attack_surface_matrix_model.csv", ["Vector"] + [x.replace("\n", " ") for x in insts], [[vecs[i].replace("\n", " ")] + mat[i].tolist() for i in range(6)])
    fig, ax = plt.subplots(figsize=(9.8, 4.5), dpi=300)
    cmap = matplotlib.colors.ListedColormap(["#E2E8F0", "#93C5FD", "#F59E0B", "#B91C1C"])
    ax.imshow(mat, cmap=cmap, vmin=1, vmax=4, aspect="auto")
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(insts, fontsize=8.4, fontweight="bold")
    ax.set_yticks(np.arange(6)); ax.set_yticklabels(vecs, fontsize=8.3)
    fig.suptitle("Author's Analytical Model: Cognitive Attack-Surface Matrix (Vectors × Institutional Targets)", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    lbls = {1: "1 Low", 2: "2 Mod", 3: "3 High", 4: "4 Critical"}
    for i in range(6):
        for j in range(5): ax.text(j, i, lbls[mat[i,j]], ha="center", va="center", fontsize=8.1, color="white" if mat[i,j]>=3 else INK, fontweight="bold" if mat[i,j]==4 else "normal")
    fig.text(0.01, 0.01, "Note: Author's analytical model (KSCCN, 2026) mapping where programmable agentic and synthetic-media leverage concentrates across state institutions.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "orig_05_attack_surface.png"), dpi=300); plt.close(fig)

def orig_06_decision_matrix():
    # (Name, Cost/Complexity 1-10, Sovereign Impact 1-10, Quadrant Color)
    pts = [
        ("Pinned MCP Gateways & Logging", 2.2, 8.8, GREEN),
        ("CBOM & PQC Procurement Clauses", 2.8, 8.5, GREEN),
        ("Active Prebunking + 8-Wk Boosters", 2.5, 7.6, GREEN),
        ("Nacra STALE/VOID C2 Lockouts", 3.8, 9.1, GREEN),
        ("Contractual Exit Rights (Data Act)", 2.0, 7.8, GREEN),
        ("DC-GP Isolated Agent Memory", 5.8, 9.2, NAVY),
        ("Vernacular Edge SLMs & Tokenisers", 6.2, 8.6, NAVY),
        ("Rapid Public Attribution Cell", 4.5, 7.4, TEAL),
        ("White Rabbit Optical Timing Grid", 7.8, 8.2, AMBER),
        ("Sovereign Neural-Data Audit Lab", 8.5, 7.0, PURPLE),
    ]
    save_csv("orig06_ministry_decision_matrix_model.csv", ["Intervention", "Cost_Complexity_1to10", "Resilience_Impact_1to10"], [(p[0], p[1], p[2]) for p in pts])
    fig, ax = plt.subplots(figsize=(10.0, 4.9), dpi=300)
    ax.axvspan(0, 5, ymin=0.5, ymax=1.0, color="#F0FDF4", alpha=0.8)
    ax.axvspan(5, 10, ymin=0.5, ymax=1.0, color="#EFF6FF", alpha=0.7)
    ax.axvline(5, color=GRAY, linestyle="--", linewidth=1.0); ax.axhline(5, color=GRAY, linestyle="--", linewidth=1.0)
    ax.text(0.3, 9.65, "IMMEDIATE 2027 NO-REGRET WINS\n(Low Cost / High Impact)", fontsize=8.0, fontweight="bold", color=GREEN, va="top")
    ax.text(5.25, 9.65, "MULTI-YEAR STRATEGIC CAPABILITIES\n(Higher Capital / High Impact)", fontsize=8.0, fontweight="bold", color=NAVY, va="top")
    for idx, (name, x, y, c) in enumerate(pts):
        ax.scatter(x, y, s=95, color=c, zorder=5)
        dx, dy = (0.18, 0.14) if idx % 2 == 0 else (0.18, -0.26)
        if x > 7.5: dx, dy = (-0.18, -0.35)
        ha = "right" if x > 7.5 else "left"
        ax.text(x + dx, y + dy, name, fontsize=7.9, fontweight="bold", color=c, ha=ha, va="center")
    ax.set_xlim(0.5, 9.8); ax.set_ylim(4.0, 10.0)
    ax.set_xlabel("Fiscal Cost & Engineering Complexity (1 = Low, 10 = High)", fontsize=8.8)
    ax.set_ylabel("Sovereign Cognitive Resilience Impact (1 = Low, 10 = High)", fontsize=8.8)
    fig.suptitle("Author's Analytical Model: Strategic Decision Matrix for Ministries & General Staffs (2027–2030)", fontsize=11.1, fontweight="bold", color=NAVY, y=0.98)
    style_ax(ax); ax.grid(True, linestyle=":", alpha=0.35, color=BORDER)
    fig.text(0.01, 0.01, "Note: Author's analytical model (KSCCN, 2026) sequencing cognitive-defence investments for fiscally constrained ministries and defence staffs.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93]); plt.savefig(os.path.join(OUT_FIG, "orig_06_decision_matrix.png"), dpi=300); plt.close(fig)

def export_extra_csvs():
    save_csv("fig05_eeas_fimi_pravda_rag.csv", ["Metric", "Value", "Unit", "Source"], [("AI-FIMI 2024", 41, "Cases", "EEAS 2026"), ("AI-FIMI 2025", 147, "Cases (+258.5%)", "EEAS 2026"), ("Russia Direct Attribution", 29, "%", "EEAS 2026"), ("China Direct Attribution", 6, "%", "EEAS 2026"), ("Taiwan NSB Hostile Accounts 2025", 45590, "Accounts (+61.6%)", "Taiwan NSB 2026"), ("Pravda All-Chatbot Retrieval Avg", 7.3, "%", "arXiv Nov 2026")])
    save_csv("fig07_memory_poisoning_persuasion.csv", ["Metric", "Value", "Unit", "Source"], [("MINJA Memory Injection", 98.2, "%", "MINJA"), ("AgentPoison Floor", 80.0, "%+", "AgentPoison"), ("MCPTox Peak", 72.8, "%", "MCPTox"), ("Persuasiveness Post-Training", 51.0, "% lift", "Science Dec 2025"), ("Prompting Lift", 27.0, "% lift", "Science Dec 2025")])
    save_csv("fig11_deepfake_cognitive_debt.csv", ["Metric", "Value", "Unit", "Source"], [("Forensic OOD Detection", "54-75", "%", "WJARR 2026"), ("Human Avg Detection (N=86,155)", 55.5, "%", "Diel et al."), ("GPT Base Exam Drop", -17, "%", "Bastani et al., PNAS 2025"), ("GPT Tutor Practice Gain", 127, "%", "Bastani et al., PNAS 2025")])
    save_csv("fig15_subword_token_tax.csv", ["Script", "Words_in_128k", "Linear_P", "Quadratic_P2"], [("English", 105000, 1.0, 1.0), ("French/German", 80200, 1.31, 1.72), ("Indonesian", 66500, 1.58, 2.50), ("Hindi", 64400, 1.63, 2.66), ("Arabic", 61800, 1.70, 2.89), ("Yoruba", 56800, 1.85, 3.42), ("Ethiopic/Amharic", 14800, 7.08, 50.13), ("N'Ko", 11800, 8.92, 79.57)])
    save_csv("orig01_ooda_sensemaking_model.csv", ["Stage", "Adversary_Hijack", "KSCCN_CounterGate"], [("Observe", "Corpus & RAG Seeding", "PQC Provenance & Post-IP PNT"), ("Orient", "Epistemic Frustration (H1)", "Nacra Control Plane & Pluralism"), ("Decide", "Persistent Memory Poisoning", "DC-GP Palimpsestic Sandbox"), ("Act", "MCP Tool-Layer Capture", "Pinned Gateways & Human Ratification")])
    save_csv("orig02_doctrine_compass_model.csv", ["Actor", "Posture_Axis", "Architecture_Axis", "IR_School"], [("PLA CDO", "Offensive", "State-Centralised", "Realist/Total-War"), ("Russia Reflexive Control", "Offensive", "State+Proxy", "Realist/Asymmetric"), ("Data Marauders", "Coercive/Extractive", "Market-Mediated", "Post-Westphalian"), ("US/NATO", "Defensive/Deterrence", "Alliance-Hierarchical", "Liberal-Institutionalist"), ("EU Regulatory", "Defensive/Statutory", "Legal-Institutional", "Liberal-Legalist"), ("Sweden/Finland/Taiwan", "Resilient", "Polycentric Civic", "Constructivist/Total-Defence"), ("KSCCN Global South", "Resilient/Autonomous", "Fluid Institutionalism", "Managed Interdependence")])
    save_csv("orig03_escalation_ladder_model.csv", ["Rung", "Name", "Threshold_Zone"], [(1, "Ambient Structural Asymmetry", "Sub-Threshold"), (2, "Infrastructural LLM/RAG Grooming", "Sub-Threshold"), (3, "Real-Time Deepfakes & Persuasion Swarms", "Sub-Threshold"), (4, "Persistent Agent Memory Poisoning", "Sub-Threshold"), (5, "Autonomous C2 & MCP Hijacking", "Sub-Threshold"), (6, "All-Domain Megacity Cognitive Incapacitation", "Armed Conflict / IHL"), (7, "Neural-Substrate Exploitation", "Armed Conflict / IHL")])
    with open(os.path.join(OUT_DATA, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Datasets — Cognitive Warfare in 2027 (KSCCN)\n\n")
        f.write("- **Author:** Dr Syed Muntasir Mamun (ORCID: 0000-0001-6845-2853)\n")
        f.write("- **Date:** 31 December 2026\n")
        f.write("- **DOI:** https://doi.org/10.5281/zenodo.25820612\n")
        f.write("- **Licence:** CC BY 4.0\n\n")
        f.write("Machine-readable CSV datasets for all 23 figures (5 originals + 12 empirical data figures + 6 original KSCCN analytical models) and 10 tables.\n")

if __name__ == "__main__":
    fig_reuters_dnr(); fig_oii_fimi(); fig_stanford_hai(); fig_sumsub_fraud()
    fig_agentic_decay(); fig_youth_platform(); fig_neurorights(); fig_itu_connectivity()
    fig_crosslingual_safety(); fig_inoculation(); fig_reg_timeline(); fig_threat_defence()
    orig_04_maturity_radar(); orig_05_attack_surface(); orig_06_decision_matrix()
    export_extra_csvs()
    print("Total figures in new_figures/:", len(os.listdir(OUT_FIG)))
    print("Total files in out/data/:", len(os.listdir(OUT_DATA)))