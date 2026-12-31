#!/usr/bin/env python3
"""KSCCN War-College Monograph PDF Builder:
Cognitive Warfare in 2027: Sovereign Orientation, Agentic Programmability, and the Post-Westphalian Architecture of Sense-Making
DOI: 10.5281/zenodo.25820612 | Date: 31 December 2026"""
import csv, os, re, sys
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (HRFlowable, Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

DOI = sys.argv[1] if len(sys.argv) > 1 else "10.5281/zenodo.25820612"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_MD = os.path.join(BASE, "source_text", "paper_source.md")
FIG_DIR = os.path.join(BASE, "figures")
OUT_DIR = os.path.join(BASE, "source", "generated")
OUT_PDF = os.path.join(OUT_DIR, "KSCCN_Cognitive_Warfare_2027.pdf")
OUT_DATA = os.path.join(OUT_DIR, "data")
os.makedirs(OUT_DIR, exist_ok=True); os.makedirs(OUT_DATA, exist_ok=True)

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("DVBI", "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVBI")
pdfmetrics.registerFont(TTFont("DVS", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVSB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVSI", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))
pdfmetrics.registerFontFamily("DVS", normal="DVS", bold="DVSB", italic="DVSI", boldItalic="DVSB")

NAVY = colors.HexColor("#1B365D")
SLATE = colors.HexColor("#2C4A6E")
TEAL = colors.HexColor("#0D7A8A")
CRIMSON = colors.HexColor("#B91C1C")
INK = colors.HexColor("#1E293B")
MUTED = colors.HexColor("#52606D")
LIGHT_BG = colors.HexColor("#F1F5F9")
CALLOUT_BG = colors.HexColor("#F8FAFC")
RULE = colors.HexColor("#CBD5E1")

W, H = A4
ML, MR, MT, MB = 20*mm, 20*mm, 20*mm, 19*mm
CW = W - ML - MR

def S(name, **kw): return ParagraphStyle(name, **kw)
ST_SERIES = S("Series", fontName="DVSB", fontSize=8.5, textColor=TEAL, spaceAfter=4)
ST_TITLE = S("Title", fontName="DVB", fontSize=17.5, leading=22, textColor=NAVY, spaceAfter=6)
ST_SUB = S("Sub", fontName="DVI", fontSize=10.5, leading=14, textColor=SLATE, spaceAfter=8)
ST_AUTHOR = S("Author", fontName="DVSB", fontSize=10.2, leading=14, textColor=INK, spaceAfter=2)
ST_META = S("Meta", fontName="DVS", fontSize=8.4, leading=12.5, textColor=MUTED, spaceAfter=2)
ST_H1 = S("H1", fontName="DVB", fontSize=13.0, leading=16.5, textColor=NAVY, spaceBefore=13, spaceAfter=5, keepWithNext=True)
ST_H2 = S("H2", fontName="DVSB", fontSize=10.6, leading=14.0, textColor=SLATE, spaceBefore=9, spaceAfter=4, keepWithNext=True)
ST_H3 = S("H3", fontName="DVSB", fontSize=9.6, leading=13.0, textColor=TEAL, spaceBefore=7, spaceAfter=3, keepWithNext=True)
ST_BODY = S("Body", fontName="DV", fontSize=9.4, leading=13.8, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=5.5)
ST_BUL = S("Bul", fontName="DV", fontSize=9.2, leading=13.4, textColor=INK, leftIndent=12, firstLineIndent=-8, spaceAfter=3.8, alignment=TA_JUSTIFY)
ST_CALL = S("Call", fontName="DV", fontSize=9.0, leading=13.2, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=3)
ST_CAP = S("Cap", fontName="DVS", fontSize=8.0, leading=11.0, textColor=MUTED, alignment=TA_LEFT, spaceBefore=3, spaceAfter=8)
ST_EQ = S("Eq", fontName="DVS", fontSize=9.2, leading=13.0, textColor=NAVY, alignment=TA_CENTER, spaceBefore=4, spaceAfter=6)
ST_TH = S("TH", fontName="DVSB", fontSize=7.8, leading=10.2, textColor=colors.white, alignment=TA_LEFT)
ST_TD = S("TD", fontName="DVS", fontSize=7.6, leading=10.2, textColor=INK, alignment=TA_LEFT)
ST_REF = S("Ref", fontName="DV", fontSize=8.2, leading=11.5, textColor=INK, leftIndent=14, firstLineIndent=-14, spaceAfter=3.2, alignment=TA_JUSTIFY)

def xml_esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def format_math_and_inline(text):
    # Convert common LaTeX expressions to clean Unicode before escaping
    rep = [
        (r"\\in", "∈"), (r"\\notin", "∉"), (r"\\approx", "≈"), (r"\\le", "≤"), (r"\\ge", "≥"),
        (r"\\times", "×"), (r"\\cdot", "·"), (r"\\to", "→"), (r"\\rightarrow", "→"),
        (r"\\infty", "∞"), (r"\\alpha", "α"), (r"\\beta", "β"), (r"\\gamma", "γ"),
        (r"\\delta", "δ"), (r"\\Delta", "Δ"), (r"\\epsilon", "ε"), (r"\\lambda", "λ"),
        (r"\\mu", "μ"), (r"\\pi", "π"), (r"\\sigma", "σ"), (r"\\Sigma", "Σ"), (r"\\tau", "τ"),
        (r"\\phi", "φ"), (r"\\Phi", "Φ"), (r"\\psi", "ψ"), (r"\\Psi", "Ψ"), (r"\\Omega", "Ω"),
        (r"\\omega", "ω"), (r"\\theta", "θ"), (r"\\Theta", "Θ"), (r"\\eta", "η"), (r"\\Pi", "Π"), (r"\\Gamma", "Γ"), (r"\\oplus", "⊕"), (r"\\subset", "⊂"), (r"\\qquad", "  "), (r"\\quad", " "), (r"\\nabla", "∇"), (r"\\partial", "∂"), (r"\\sum", "Σ"),
        (r"\\mathcal\{([^}]+)\}", r"\1"), (r"\\mathbb\{([^}]+)\}", r"\1"),
        (r"\\text\{([^}]+)\}", r"\1"), (r"\\mathrm\{([^}]+)\}", r"\1"),
        (r"\\operatorname\{([^}]+)\}", r"\1"), (r"\\frac\{([^}]+)\}\{([^}]+)\}", r"(\1)/(\2)"),
        (r"\\left", ""), (r"\\right", ""), (r"\\!", ""), (r"\\,", " "), (r"\\;", " "),
    ]
    def clean_math(m):
        s = m.group(1)
        for pat, sub in rep: s = re.sub(pat, sub, s)
        s = re.sub(r"\^\{([^}]+)\}", r"<sup>\1</sup>", s)
        s = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", s)
        s = re.sub(r"\^([A-Za-z0-9\+\-])", r"<sup>\1</sup>", s)
        s = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", s)
        s = s.replace("{", "").replace("}", "").replace("\\", "")
        return s
    # First mark inline math with placeholders so xml_esc does not break sup/sub
    maths = []
    def hold_math(m):
        maths.append(clean_math(m))
        return f"@@MATH{len(maths)-1}@@"
    text = re.sub(r"\$\$([^$]+)\$\$", hold_math, text, flags=re.S)
    text = re.sub(r"\$(?!\d)([^$\n]+)\$", hold_math, text)
    text = xml_esc(text)
    # Markdown bold & italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"`([^`]+)`", r"<font name='DVS' size='8.5'>\1</font>", text)
    for i, mv in enumerate(maths):
        # Escape &, <, > except our sup/sub tags
        mv_e = mv.replace("&", "&amp;")
        text = text.replace(f"@@MATH{i}@@", f"<i>{mv_e}</i>")
    return text

def preprocess_source(raw):
    # The repository text is the version prepared for the published PDF.
    return raw

def add_fig(story, path, fig_num, caption, max_h=118*mm):
    im = PILImage.open(path)
    iw, ih = im.size
    w = CW
    h = w * (ih / float(iw))
    if h > max_h:
        h = max_h; w = h * (iw / float(ih))
    img = Image(path, width=w, height=h)
    cap = Paragraph(f"<b>Figure {fig_num}.</b> {format_math_and_inline(caption)}", ST_CAP)
    story.append(KeepTogether([Spacer(1, 3), img, cap]))

def add_table(story, headers, rows, tbl_num, caption, col_widths=None):
    data = [[Paragraph(format_math_and_inline(h), ST_TH) for h in headers]]
    for r in rows:
        data.append([Paragraph(format_math_and_inline(str(c)), ST_TD) for c in r])
    if not col_widths:
        col_widths = [CW / len(headers)] * len(headers)
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT_BG]),
        ("GRID", (0,0), (-1,-1), 0.4, RULE),
        ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    cap = Paragraph(f"<b>Table {tbl_num}.</b> {format_math_and_inline(caption)}", ST_CAP)
    story.append(Spacer(1, 4)); story.append(t); story.append(cap)

def callout_box(title, paragraphs, border_col=NAVY):
    body = [Paragraph(f"<b>{xml_esc(title)}</b>", S("CT", fontName="DVSB", fontSize=9.2, textColor=border_col, spaceAfter=4))]
    for p in paragraphs:
        body.append(Paragraph(format_math_and_inline(p), ST_CALL))
    t = Table([[body]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), CALLOUT_BG),
        ("LINEBEFORE", (0,0), (0,-1), 3.0, border_col),
        ("BOX", (0,0), (-1,-1), 0.4, RULE),
        ("TOPPADDING", (0,0), (-1,-1), 7), ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING", (0,0), (-1,-1), 10), ("RIGHTPADDING", (0,0), (-1,-1), 9),
    ]))
    return t

# Map of figures to insert right after specific section headings (strictly ascending 1..23!)
AFTER_HEADING_FIGS = {
    "1.1": [(1, os.path.join(FIG_DIR, "fig01_reuters_dnr.png"), "Global Sense-Making Fracture: News trust fell to a ten-year low of 37% across 48 markets in 2026 while social and video platforms overtook owned publisher sites (54% vs. 51%). Source: Reuters Institute Digital News Report 2026 (16 June 2026).")],
    "1.2": [(2, os.path.join(FIG_DIR, "fig02_ooda_sensemaking.png"), "Author's Analytical Model (KSCCN, 2026; interactive HTML included in companion archive): The Cognitive-Warfare Kill Chain & Post-Boyd Sense-Making OODA Loop, contrasting adversary programmable hijacking against KSCCN sovereign counter-gates.")],
    "1.3": [(3, os.path.join(FIG_DIR, "fig03_oii_fimi.png"), "Industrialisation of Information Manipulation (2017–2026): Geographic diffusion from 28 countries (OII 2017) to 100+ targeted states (EEAS 2026), alongside a 258.5% year-on-year surge in AI-enabled FIMI incidents (41 to 147). Sources: Oxford Internet Institute; EEAS 4th FIMI Threat Report (March 2026).")],
    "2.1": [(4, os.path.join(FIG_DIR, "fig04_doctrine_compass.png"), "Author's Analytical Model (KSCCN, 2026; interactive HTML included in companion archive): Comparative Cognitive Doctrine Compass positioning major state, alliance, commercial, and Global South doctrines across posture and institutional architecture.")],
    "2.3": [(5, os.path.join(FIG_DIR, "fig05_cognitive_warfare_fimi.png"), "Industrialisation of Cognitive Warfare: EEAS 4th FIMI Report attribution breakdown, Taiwan NSB hostile-account expansion (+61.6%), and Pravda network RAG retrieval rates across major AI chatbots. Interactive HTML included in companion archive. Sources: EEAS (2026); Taiwan NSB (2026); arXiv Pravda RAG Audit (Nov 2026).")],
    "2.4": [(6, os.path.join(FIG_DIR, "fig06_stanford_hai.png"), "AI Capital Concentration vs. Rising AI Incidents: Global corporate AI investment reached $581.7B in 2025 (+129.9% YoY, led by $285.9B in US private capital) while documented AI incidents rose 55.4% to 362 and the US–China frontier model gap narrowed to 2.7%. Source: Stanford HAI AI Index Report 2026.")],
    "3.2": [(7, os.path.join(FIG_DIR, "fig07_agentic_attack_surface.png"), "The Agentic Cognitive Attack Surface & Persuasion-Tuned Models: Empirical vulnerability rates across persistent memory poisoning (MINJA 98.2%, AgentPoison >80%), MCP tool poisoning (MCPTox 72.8%), and persuasiveness post-training (+51% lift). Interactive HTML included in companion archive. Sources: Hackenburg et al., Science (Dec 2025); ACM CCS AISec (2026); KSCCN synthesis."),
            (8, os.path.join(FIG_DIR, "fig08_sumsub_fraud.png"), "Deepfake Divergence & Enterprise AI-Agent Governance Blind Spots: While overall identity fraud fell 28% in 2026, deepfake fraud surged +31% globally (+41% in Europe), 53% of surveyed enterprises detected or suspected AI-agent fraud, and fewer than 25% log what their agents do. Source: Sumsub Identity Fraud Report 2026–2027 (17 Nov 2026).")],
    "3.3": [(9, os.path.join(FIG_DIR, "fig09_agentic_decay.png"), "Author's Analytical Model (KSCCN, 2026): Compound Agentic Reliability Decay (1-p)^n under 5%, 8%, and 12% per-step error/poisoning rates versus KSCCN human-ratification gates every four steps, illustrating why unbounded 15-step autonomous chains collapse to 28.6% reliability.")],
    "3.4": [(10, os.path.join(FIG_DIR, "fig10_attack_surface.png"), "Author's Analytical Model (KSCCN, 2026): Three-Dimensional Cognitive Attack-Surface Matrix mapping six programmable and synthetic threat vectors against five core institutional targets.")],
    "4.1": [(11, os.path.join(FIG_DIR, "fig11_deepfake_cognitive_debt.png"), "Synthetic-Reality Collapse & Cognitive Debt: Out-of-distribution deepfake detection decay (54–75%), human detection accuracy near chance (55.5%, N=86,155), youth AI companion uptake (72%), and Bastani et al. (PNAS 2025) exam-performance divergence. Interactive HTML included in companion archive.")],
    "4.3": [(12, os.path.join(FIG_DIR, "fig12_youth_platform.png"), "Audience Drift & Developmental Exposure: Rise of passive news consumption (16% to 25%) and chatbot news usage (16% under-35) alongside youth AI companion uptake (72%), harmful-reply rates to simulated 13-year-olds (53%), and cognitive offloading signals. Sources: Reuters DNR 2026; Common Sense Media (2025); MIT Media Lab EEG Preprint.")],
    "5.3": [(13, os.path.join(FIG_DIR, "fig13_neurorights.png"), "Neural Substrate Governance Timeline (2021–2028): Convergence from Chile's 2021 constitutional amendment to UNESCO's November 2025 Neurotechnology Ethics Recommendation, ICRC's February 2026 combatant neuroenhancement legal warning, and the December 2026 brain foundation-model inflection.")],
    "6.1": [(14, os.path.join(FIG_DIR, "fig14_itu_connectivity.png"), "Global Digital Divide (ITU November 2026): While 76% of humanity (6.3 billion people) was online in 2026, low-income countries stood at 32% and LDCs at 41% (with 2.0 billion still offline), compounding semantic sovereignty asymmetries. Source: ITU Facts and Figures 2026.")],
    "6.2": [(15, os.path.join(FIG_DIR, "fig15_subword_tokenisation.png"), "Subword Token Tax 2.0: Effective context-window erosion inside a 128,000-token frontier model across scripts, from 105,000 words in English down to 14,800 words in Ethiopic/Amharic and 11,800 words in N'Ko. Interactive HTML included in companion archive. Sources: Somide (2026); AfricaNLP (2026)."),
            (16, os.path.join(FIG_DIR, "fig16_crosslingual_safety.png"), "Semantic Sovereignty Cliff: Quadratic attention compute multipliers (P²) reaching 50.13× for Ethiopic/Amharic and 79.57× for N'Ko alongside unsteered low-resource safety refusal collapse (14–30%) and 75.8% human adaptive red-team harm rates. Sources: Somide (arXiv:2606.24460); AfricaNLP (2026).")],
    "7.2": [(17, os.path.join(FIG_DIR, "fig17_inoculation.png"), "Author's Analytical Synthesis (KSCCN, 2026): Illustrative psychological-inoculation decay curves (single-shot vs. 8-week active boosters) and comparative institutional maturity across Sweden (MPA), Finland (Total Defence), and Taiwan (Rapid Attribution).")],
    "7.3": [(18, os.path.join(FIG_DIR, "fig18_escalation_ladder.png"), "Author's Analytical Model (KSCCN, 2026; interactive HTML included in companion archive): The 2027–2035 Cognitive Operations Escalation Ladder (Rungs 1–7), delineating sub-threshold grey-zone exploitation from armed-conflict and neural-substrate escalation."),
            (19, os.path.join(FIG_DIR, "fig19_dual_core_cognitive_defence.png"), "The Dual-Core Cognitive Defence Stack: KSCCN's integrated five-layer sovereign reference architecture spanning crypto-agile PNT roots, Dual-Core Palimpsest sandboxes, Nacra epistemic control, constitutional invariants, and whole-of-society inoculation.")],
    "8.1": [(20, os.path.join(FIG_DIR, "fig20_reg_timeline.png"), "Global Regulatory Convergence (2025–2027): Timeline of binding statutory instruments shifting cognitive governance from soft ethics to design liability, mandatory watermarking, post-quantum hardware roots, and cloud switching-fee abolition.")],
    "8.2": [(21, os.path.join(FIG_DIR, "fig21_threat_defence.png"), "Author's Analytical Model (KSCCN, 2026): Architectural Threat-to-Defence Mapping Matrix demonstrating how the five-layer KSCCN stack provides defence-in-depth across all eight cognitive threat vectors.")],
}

def parse_md_table(lines):
    rows = []
    for ln in lines:
        ln = ln.strip().strip("|")
        cells = [c.strip() for c in ln.split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells): continue
        rows.append(cells)
    return rows[0], rows[1:]

def build():
    raw = preprocess_source(open(SRC_MD, encoding="utf-8").read())
    story = []

    # --- FRONT MATTER ---
    story.append(Paragraph("KSC / KSCCN WORKING PAPER  ·  STRATEGIC MONOGRAPH SERIES  ·  31 DECEMBER 2026", ST_SERIES))
    story.append(Paragraph("Cognitive Warfare in 2027: Sovereign Orientation, Agentic Programmability, and the Post-Westphalian Architecture of Sense-Making", ST_TITLE))
    story.append(Paragraph("A Global Strategic-Studies Assessment, Empirical Audit, and Five-Layer Sovereign Defence Architecture", ST_SUB))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceBefore=2, spaceAfter=7))
    story.append(Paragraph("Dr Syed Muntasir Mamun", ST_AUTHOR))
    story.append(Paragraph("ORCID: 0000-0001-6845-2853  |  DOI: https://doi.org/10.5281/zenodo.25820612  |  Licence: CC BY 4.0", ST_META))
    story.append(Paragraph("Written in the author's personal academic capacity; views are personal. Interactive HTML graphics and machine-readable CSV datasets accompany this record on Zenodo.", ST_META))
    story.append(Spacer(1, 6))

    # --- ABSTRACT ---
    story.append(callout_box("Abstract", [
        "By 2027, cognitive warfare has crossed a structural phase transition from mass-audience persuasion to the architectural programmability of hybrid human–agentic sense-making. Drawing on verified 2025–2026 empirical datasets (Reuters Institute Digital News Report 2026, EEAS 4th FIMI Threat Report, Stanford AI Index 2026, Sumsub Identity Fraud Report 2026–2027, ITU Facts and Figures 2026, and cross-lingual tokenisation audits), this monograph synthesises twenty-three numbered figures—including six original KSCCN analytical models—and ten structured tables into a unified strategic framework. It demonstrates how persistent agent memory poisoning (OWASP ASI06), Model Context Protocol (MCP) tool hijacking, persuasion-tuned conversational swarms (+51% lift), forensic deepfake detection decay, brain foundation-model decoding, and the non-Latin Subword Token Tax (50–80× quadratic compute penalties) erode Westphalian orientation below the threshold of armed conflict. In response, the paper specifies KSCCN's five-layer Dual-Core Cognitive Defence Stack, maps doctrinal implications across major strategic schools, and provides a full war-college Teaching Annex with a 90-minute tabletop wargame (Exercise ORIENTATION-27)."
    ], border_col=NAVY))
    story.append(Spacer(1, 7))

    # --- INTELLIGENCE-ASSESSMENT EXECUTIVE SUMMARY & KEY JUDGMENTS ---
    story.append(Paragraph("Executive Summary: Intelligence Assessment &amp; Key Judgments (2027–2030)", ST_H1))
    story.append(Paragraph("Written in the format of a national strategic-intelligence estimate for war colleges, general staffs, and foreign ministries, the six Key Judgments below summarise the evidentiary core of this monograph. Confidence levels reflect source convergence across peer-reviewed empirical studies, multilateral threat reports (EEAS, ITU, UNESCO, NATO StratCom COE, ICRC), and reproducible security audits.", ST_BODY))
    kjs = [
        ("Key Judgment 1 — Phase Transition to Agentic Programmability [HIGH CONFIDENCE]:", "Adversarial cognitive operations in 2027 no longer rely primarily on persuading human eyeballs; they target persistent AI agent memories (MINJA 98.2%, AgentPoison >80%), retrieval-augmented generation pipelines (Pravda network 15M+ articles), and MCP tool gateways (72.8% peak tool-poisoning rate), converting one-off injections into standing institutional directives."),
        ("Key Judgment 2 — Collapse of Passive Forensic Detection [HIGH CONFIDENCE]:", "As global news trust hits a ten-year low of 37% (Reuters Institute DNR 2026) and deepfake fraud rises +31% globally (+41% in Europe, Sumsub 2026–2027), out-of-distribution forensic detectors degrade to 54–75% accuracy while human detection averages 55.5%—requiring a decisive pivot from reactive detection to cryptographic provenance (PQC + C2PA v2.4) and spacetime distance bounding."),
        ("Key Judgment 3 — Compound Reliability Decay in Autonomous Chains [HIGH CONFIDENCE]:", "Unbounded multi-step agentic workflows suffer exponential reliability collapse ((1-p)^n: 51.3% at 8 steps and 28.6% at 15 steps at an 8% per-step error/poisoning rate), making mandatory human-ratification gates and Dual-Core Governed Palimpsest (DC-GP) memory isolation indispensable for command-and-control and public administration."),
        ("Key Judgment 4 — Structural Semantic Subjugation in the Global South [HIGH CONFIDENCE]:", "With 2.0 billion people still offline and low-income connectivity at 32% (ITU Nov 2026), non-Latin scripts face 50–80× quadratic attention compute penalties (Token Tax 2.0) and cross-lingual safety refusal collapse (14–30%), turning linguistic infrastructure into a decisive frontline of cognitive sovereignty."),
        ("Key Judgment 5 — Sub-Threshold International Law & Escalation Gap [MODERATE-HIGH CONFIDENCE]:", "Rungs 1–5 of the 2027–2035 Cognitive Escalation Ladder—from corpus grooming to autonomous C2 hijacking—operate systematically below International Humanitarian Law armed-conflict thresholds, while binding 2026–2027 statutory shields (EU DSA, AI Act Art. 50, Data Act, California SB 942) remain geographically uneven."),
        ("Key Judgment 6 — Emerging Neural-Substrate & Youth Cognitive-Debt Risks [MODERATE CONFIDENCE]:", "December 2026 brain foundation models (308M-parameter encoders) and high youth AI-companion uptake (72% of US teens; 53% harmful-reply rate to simulated 13-year-olds) create compounding developmental and neurorights vulnerabilities that outpace UNESCO (2025) and ICRC (2026) soft-law guardrails."),
    ]
    story.append(callout_box("Summary of Key Judgments (2027 Horizon)", [f"**{a}** {b}" for a, b in kjs], border_col=TEAL))
    story.append(Spacer(1, 6))

    # --- PARSE & RENDER FULL SOURCE.MD (100% VERBATIM PRESERVATION) ---
    lines = raw.splitlines()
    i = 0
    tbl_counter = 0
    cur_sub = None
    inserted_subs = set()
    # Skip top H1 title line if present
    while i < len(lines) and (not lines[i].strip() or lines[i].startswith("# ")):
        i += 1

    def flush_figs_for(sub_key):
        if sub_key and sub_key in AFTER_HEADING_FIGS and sub_key not in inserted_subs:
            inserted_subs.add(sub_key)
            for fnum, fpath, fcap in AFTER_HEADING_FIGS[sub_key]:
                add_fig(story, fpath, fnum, fcap)

    while i < len(lines):
        ln = lines[i].rstrip()
        s = ln.strip()
        if not s:
            i += 1; continue
        # Skip markdown image embeds from source.md (we place high-res numbered versions cleanly in exact sequence)
        if re.match(r"^!\[.*\]\(.*\)$", s):
            i += 1; continue
        if s.startswith("## "):
            flush_figs_for(cur_sub); cur_sub = None
            story.append(Paragraph(format_math_and_inline(s[3:].strip()), ST_H1))
            i += 1; continue
        if s.startswith("### "):
            flush_figs_for(cur_sub)
            htxt = s[4:].strip()
            m = re.match(r"^(\d+\.\d+)", htxt)
            cur_sub = m.group(1) if m else None
            story.append(Paragraph(format_math_and_inline(htxt), ST_H2))
            i += 1; continue
        if s.startswith("#### "):
            story.append(Paragraph(format_math_and_inline(s[5:].strip()), ST_H3))
            i += 1; continue
        # Markdown Table
        if s.startswith("|") and i + 1 < len(lines) and lines[i+1].strip().startswith("|"):
            tlines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tlines.append(lines[i]); i += 1
            hdr, rows = parse_md_table(tlines)
            tbl_counter += 1
            # Export original table CSV too
            with open(os.path.join(OUT_DATA, f"table0{tbl_counter}_source.csv"), "w", newline="", encoding="utf-8") as cf:
                cw = csv.writer(cf); cw.writerow(hdr); cw.writerows(rows)
            add_table(story, hdr, rows, tbl_counter, f"Analytical synthesis table from source monograph (Section {cur_sub or tbl_counter}).")
            continue
        # Blockquote / display equation
        if s.startswith("> "):
            q = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                q.append(lines[i].strip()[2:]); i += 1
            story.append(callout_box("Analytical Note", [" ".join(q)], border_col=SLATE))
            story.append(Spacer(1, 4))
            continue
        if s.startswith("$"):
            eq_lines = [s]; i += 1
            if not (s.endswith("$") and len(s) > 4):
                while i < len(lines):
                    eq_lines.append(lines[i].strip()); i += 1
                    if eq_lines[-1].endswith("$"): break
            story.append(Paragraph(format_math_and_inline(" ".join(eq_lines)), ST_EQ))
            continue
        # Bullet list
        if re.match(r"^[-*]\s+", s) or re.match(r"^\d+\.\s+", s):
            txt = re.sub(r"^([-*]|\d+\.)\s+", "", s)
            story.append(Paragraph("•  " + format_math_and_inline(txt), ST_BUL))
            i += 1; continue
        # Regular paragraph
        p_lines = [s]; i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt.startswith("#") or nxt.startswith("|") or nxt.startswith("> ") or re.match(r"^([-*]|\d+\.)\s+", nxt) or nxt.startswith("![") or (nxt.startswith("$$") and nxt.endswith("$$")):
                break
            p_lines.append(nxt); i += 1
        story.append(Paragraph(format_math_and_inline(" ".join(p_lines)), ST_BODY))
    flush_figs_for(cur_sub)

    # --- PART IX: IMPLICATIONS FOR STRATEGIC DOCTRINE & ACTIONABLE RECOMMENDATIONS ---
    story.append(PageBreak())
    story.append(Paragraph("Part IX: Implications for Strategic Doctrine and Actionable Recommendations", ST_H1))
    story.append(Paragraph("Translating the empirical audit in Parts I–VIII into war-college doctrine requires retiring two twentieth-century assumptions: first, that cognitive operations are merely an adjunct to kinetic firepower; and second, that sovereign resilience can be outsourced to commercial frontier-AI vendors. Across Realist, Liberal-Institutionalist, and Constructivist strategic schools, orientation is now the decisive centre of gravity (Figures 2, 4, and 18). Figures 22 and 23 provide a five-level Sovereign Orientation Maturity Model and a capital-sequenced Ministry Decision Matrix designed for defence staffs, foreign ministries, and central banks.", ST_BODY))
    add_fig(story, os.path.join(FIG_DIR, "fig22_maturity_radar.png"), 22, "Author's Analytical Model (KSCCN, 2026): Sovereign Orientation Maturity Model (Levels 1–5) & Policy-Options Radar contrasting a baseline exposed state (average 1.1) with a KSCCN Managed-Interdependence posture (average 4.4).")
    add_fig(story, os.path.join(FIG_DIR, "fig23_decision_matrix.png"), 23, "Author's Analytical Model (KSCCN, 2026): Strategic Decision Matrix for Ministries & General Staffs (2027–2030), sequencing immediate no-regret 2027 controls against multi-year sovereign capabilities.")

    story.append(Paragraph("9.1 Doctrinal Implications for Defence Colleges and General Staffs", ST_H2))
    for b in [
        "**Elevate Sense-Making to a Co-Equal Operational Domain:** Integrate cognitive-orientation audits alongside air, land, maritime, space, and cyber planning; treat persistent agent memory stores (OWASP ASI06) and MCP gateways as Tier-1 command-and-control terrain.",
        "**Enforce 'Agents Drive, Humans Ratify' as Standing Rules of Engagement:** Cap autonomous workflow depth at four steps without a cryptographically logged human ratification gate (Figure 9), preventing compound error and sleeper-directive cascades.",
        "**Institutionalise Sub-Threshold Deterrence by Denial:** Because Rungs 1–5 of the Cognitive Escalation Ladder (Figure 18) fall below IHL armed-conflict triggers, deterrence rests on architectural denial (Nacra STALE/VOID lockouts, DC-GP memory isolation, PQC hardware roots) rather than threatened kinetic retaliation."
    ]: story.append(Paragraph("•  " + format_math_and_inline(b), ST_BUL))

    story.append(Paragraph("9.2 Sequenced Policy Recommendations (2027–2030)", ST_H2))
    for b in [
        "**Immediate No-Regret Wins (Q1–Q4 2027):** Mandate Cryptographic Bills of Materials (CBOM) and PQC-ready procurement; deploy pinned, logged MCP gateways across all ministries; invoke EU Data Act-style zero-fee cloud exit clauses; launch 8-week boosted active prebunking programmes for civil servants and military officers.",
        "**Medium-Term Sovereign Architecture (2028–2029):** Deploy Dual-Core Governed Palimpsest (DC-GP) memory isolation across diplomatic, defence, and central-bank AI stacks; pool regional Global South compute to train vernacular-native tokenisers and 7B–14B edge SLMs, eliminating the 50–80× Token Tax cliff (Figures 15–16).",
        "**Structural Multilateral & Youth Safeguards (2029–2030+):** Operationalise UNESCO (2025) neurorights norms into binding domestic neural-data privacy statutes; prohibit unverified AI-companion profiling of minors; establish a Joint Global South Cognitive Attribution & Provenance Consortium."
    ]: story.append(Paragraph("•  " + format_math_and_inline(b), ST_BUL))

    # --- PART X: STATISTICAL ANNEX (TABLES 6-10) ---
    story.append(PageBreak())
    story.append(Paragraph("Part X: Statistical Annex (Verified Empirical &amp; Doctrinal Benchmarks)", ST_H1))
    story.append(Paragraph("Tables 6 through 10 consolidate the primary empirical datasets, comparative doctrinal matrices, and binding statutory milestones underlying Figures 1–23. Machine-readable CSV copies of every table and figure accompany this record in out/data/.", ST_BODY))

    t6_h = ["Indicator", "2024/25", "2026 Value", "Change / Context", "Primary Source"]
    t6_r = [
        ["Global Trust in News (48 markets)", "40%", "37%", "10-year low; fell in 29/48 markets", "Reuters Institute DNR 2026"],
        ["Social / Video Platform News Access", "—", "54%", "Overtakes owned publisher sites (51%)", "Reuters Institute DNR 2026"],
        ["AI Chatbots for News (Global / U35)", "7% / —", "10% / 16%", "+3 pp global YoY; 16% under-35", "Reuters Institute DNR 2026"],
        ["Concern About Fake News Online", "58%", "62%", "Broadly elevated across 48 markets", "Reuters Institute DNR 2026"],
        ["Organised Manipulation (Countries)", "81 (2020)", "100+ targeted", "Up from 28 countries in 2017", "OII / EEAS 4th FIMI (2026)"],
        ["AI-Enabled FIMI Incidents (EEAS)", "41", "147 (2025)", "+258.5% YoY; 27.2% of 540 cases", "EEAS 4th FIMI Report (Mar 2026)"],
        ["Taiwan NSB Hostile Accounts", "28,216", "45,590 (2025)", "+61.6% YoY; 2.31M messages", "Taiwan NSB (Jan 2026)"],
    ]
    add_table(story, t6_h, t6_r, 6, "Global Sense-Making Fracture & Information Manipulation Indicators (2024–2026).", [44*mm, 18*mm, 22*mm, 46*mm, 40*mm])

    t7_h = ["Indicator", "Metric", "Value", "Strategic Implication", "Primary Source"]
    t7_r = [
        ["Global Corporate AI Investment (2025)", "USD", "$581.69B", "+129.9% YoY; extreme capital concentration", "Stanford AI Index 2026"],
        ["US vs. China Private AI Investment", "USD", "$285.9B vs $12.4B", "Excludes PRC state funds; 2.7% arena gap", "Stanford AI Index 2026"],
        ["Documented AI Incidents (2024->2025)", "Cases", "233 -> 362", "+55.4% YoY operational harm growth", "Stanford AI Index 2026"],
        ["Deepfake Fraud YoY (Global / Europe)", "% YoY", "+31% / +41%", "Total ID fraud fell -28% as attacks deepened", "Sumsub Report (Nov 2026)"],
        ["Enterprise AI-Agent Fraud Detected", "% firms", "53%", "49% faced prompt/instruction hijack", "Sumsub Report (Nov 2026)"],
        ["Enterprises Logging AI Agent Actions", "% firms", "<25%", "Only 37% can verify agent authorisation", "Sumsub Report (Nov 2026)"],
    ]
    add_table(story, t7_h, t7_r, 7, "AI Capital Concentration, Incident Escalation & Agentic Fraud Benchmarks (2025–2026).", [46*mm, 16*mm, 24*mm, 46*mm, 38*mm])

    t8_h = ["Group / Script", "Connectivity / Words", "Linear P", "Quadratic P²", "Primary Source"]
    t8_r = [
        ["High-Income Countries (Internet)", "93% online", "—", "—", "ITU Facts & Figures 2026"],
        ["World Average (6.3B online / 2.0B off)", "76% online", "—", "—", "ITU Facts & Figures 2026"],
        ["LDCs / Africa / Low-Income", "41% / 42% / 32%", "—", "—", "ITU Facts & Figures 2026"],
        ["English (128k Context Baseline)", "105,000 words", "1.00×", "1.00×", "Somide (2026) / AfricaNLP"],
        ["Hindi / Arabic / Yoruba", "64.4k / 61.8k / 56.8k", "1.63–1.85×", "2.66–3.42×", "Somide (2026) / AfricaNLP"],
        ["Ethiopic (Amharic) / N'Ko", "14.8k / 11.8k words", "7.08–8.92×", "50.13–79.57×", "Somide (2026) / AfricaNLP"],
        ["Low-Resource Unsteered Refusal", "14%–30% refusal", "—", "75.8% adaptive harm", "AfricaNLP 2026 Red-Team"],
    ]
    add_table(story, t8_h, t8_r, 8, "Global Connectivity & Semantic Sovereignty Asymmetry (2026).", [46*mm, 34*mm, 20*mm, 28*mm, 42*mm])

    t9_h = ["Strategic School / Actor", "Core Doctrinal Concept", "Primary Instrument", "Structural Vulnerability"]
    t9_r = [
        ["US / NATO (ACT & StratCom COE)", "Cognitive Domain & Decision Protection", "Alliance resilience, StratCom, C2 hardening", "Constitutive invisibility; 32-nation consensus lag"],
        ["PLA (ISF / Three Warfares)", "Cognitive Domain Operations (Mind Superiority)", "All-domain megacity siege + AI influence", "High centralisation; external trust deficit"],
        ["Russia (Reflexive Control)", "Target Decision-Calculus Engineering", "Pravda RAG grooming, deniable proxies", "Empirical data-void ceiling in high-trust media"],
        ["EU Regulatory Shield", "Statutory Design Liability & Exit Rights", "DSA (6% fines), AI Act Art. 50, Data Act", "Extraterritorial enforcement & compute gap"],
        ["Sweden / Finland / Taiwan", "Whole-of-Society Psychological Defence", "MPA, K-12 media literacy, rapid attribution", "Requires sustained peacetime civic trust"],
        ["KSCCN Global South Model", "Managed Interdependence & Fluidity", "5-layer Dual-Core stack, vernacular SLMs", "Needs pooled regional compute & procurement discipline"],
    ]
    add_table(story, t9_h, t9_r, 9, "Comparative Strategic-School & Major-Actor Cognitive Doctrines (2026–2027).", [38*mm, 42*mm, 45*mm, 45*mm])

    t10_h = ["Effective Date", "Instrument", "Jurisdiction", "Binding Operational Mandate"]
    t10_r = [
        ["Nov 2025", "Neurotechnology Ethics Rec.", "UNESCO (Global)", "Mental privacy, cognitive liberty & neural-data norms"],
        ["2025–2026", "Digital Services Act (DSA)", "European Union", "Systemic-risk mitigation; fines up to 6% global turnover"],
        ["2 Aug 2026", "EU AI Act Article 50", "European Union", "Mandatory machine-readable synthetic-media watermarking"],
        ["2 Dec 2026", "California SB 942", "California (US)", "Free AI-provenance detection & latent disclosures"],
        ["1 Jan 2027", "NSA CNSA 2.0 Gate", "United States", "Post-quantum hardware roots of trust for NSS"],
        ["12 Jan 2027", "EU Data Act Switching Ban", "European Union", "Abolition of cloud egress/switching fees; sovereign exit"],
    ]
    add_table(story, t10_h, t10_r, 10, "Global Regulatory & Standards Convergence Matrix (2025–2027).", [24*mm, 38*mm, 30*mm, 78*mm])

    # Export Annex CSVs
    for idx, (hh, rr) in enumerate([(t6_h,t6_r),(t7_h,t7_r),(t8_h,t8_r),(t9_h,t9_r),(t10_h,t10_r)], start=6):
        with open(os.path.join(OUT_DATA, f"table{idx:02d}_annex.csv"), "w", newline="", encoding="utf-8") as cf:
            cw = csv.writer(cf); cw.writerow(hh); cw.writerows(rr)

    # --- PART XI: TEACHING ANNEX (SEMINAR QUESTIONS + 90-MIN TABLETOP WARGAME) ---
    story.append(PageBreak())
    story.append(Paragraph("Part XI: Teaching Annex for War Colleges &amp; Strategic-Studies Seminars", ST_H1))
    story.append(Paragraph("This Teaching Annex is designed for graduate seminars, defence-staff colleges, and diplomatic academies adopting this monograph as a core syllabus text. It provides eight structured discussion questions mapped to Parts I–VIII and a complete 90-minute tabletop exercise (Exercise ORIENTATION-27).", ST_BODY))
    story.append(Paragraph("11.1 Graduate &amp; Staff-College Seminar Discussion Questions", ST_H2))
    qs = [
        "**Q1 (Post-Westphalian Orientation — Part I):** Why does Boyd's classical OODA loop fail when human orientation is mediated by stochastic AI agents, and how does sheaf-theoretic cohomology (H¹ frustration) operationalise societal polarisation more precisely than simple sentiment polling?",
        "**Q2 (Comparative Doctrine — Part II):** Compare PLA Cognitive Domain Operations, Russian Reflexive Control, and NATO's cognitive resilience posture using Figure 4. Where do commercial 'Data Marauders' destabilise both offensive and defensive state doctrines?",
        "**Q3 (Agentic Programmability — Part III):** Given MINJA (98.2%) and MCPTox (72.8%) attack success rates alongside Sumsub's finding that fewer than 25% of enterprises log AI-agent actions, what minimum architectural controls should a Ministry of Defence require before deploying agentic logistics or intelligence aids?",
        "**Q4 (Provenance vs. Detection — Part IV):** If forensic deepfake detectors collapse to 54–75% out-of-distribution accuracy and human accuracy hovers near chance (55.5%), should public budgets shift entirely from detection to C2PA/PQC provenance and Nacra epistemic control?",
        "**Q5 (Neural Substrate & IHL — Part V):** Evaluate the ICRC's February 2026 warning on defensive combatant neuroenhancement. At what point does cognitive augmentation compromise the moral agency required for command responsibility under International Humanitarian Law?",
        "**Q6 (Semantic Sovereignty — Part VI):** Explain how a 50–80× quadratic attention compute penalty (Token Tax 2.0) interacts with cross-lingual safety collapse (14–30% refusal) to create a structural vulnerability in Global South crises. How realistic is regional compute pooling for vernacular SLMs?",
        "**Q7 (Escalation Control — Part VII):** Using Figure 18 (Rungs 1–7), where should a mid-sized state draw its red lines for public attribution, economic sanctions, or cyber counter-operations without inadvertently triggering kinetic escalation?",
        "**Q8 (Design Liability — Part VIII):** Assess whether the EU's 2026–2027 statutory triad (DSA, AI Act Art. 50, Data Act) constitutes a viable global template for non-EU states seeking 'managed interdependence' without building autarkic frontier models."
    ]
    for q in qs: story.append(Paragraph("•  " + format_math_and_inline(q), ST_BUL))

    story.append(Paragraph("11.2 Tabletop Wargame Scenario: Exercise ORIENTATION-27 (90 Minutes)", ST_H2))
    story.append(callout_box("Scenario Brief — Exercise ORIENTATION-27 (Littoral Developing State, Election & Maritime Crisis)", [
        "**Setting:** A maritime Global South democracy of 65 million people (Maturity Level 2 on Figure 22) enters a contested parliamentary election alongside a commercial maritime standoff. Government ministries rely on imported cloud LLMs and unlogged MCP workflow agents; vernacular news circulates primarily over encrypted messaging and short-form video.",
        "**Cells (12–24 participants):** Blue Cell (National Security Council: Defence, Foreign Affairs, Central Bank, Telecoms Regulator); Red Cell (State-backed FIMI Directorate + deniable proxy network); White Cell (Control & Adjudication using Figure 21 Threat-Defence Matrix).",
        "**Inject 1 (T+0h — Rung 2/3 Synthetic & RAG Shock):** A hyper-realistic voice/video deepfake of the Central Bank Governor announcing capital controls goes viral in the vernacular language while a Pravda-style multilingual content flood causes major international AI chatbots to retrieve fabricated sovereign-default narratives. Blue Cell has 20 minutes to decide attribution, liquidity communication, and provenance verification.",
        "**Inject 2 (T+12h — Rung 4/5 Agentic C2 & MCP Hijack):** Red Cell exploits an unpinned MCP document-summarisation tool in the Ministry of Defence logistics portal to inject a persistent memory directive (OWASP ASI06), silently rerouting coastal-patrol fuel allocations and delaying maritime-domain awareness alerts. Blue Cell must diagnose whether the anomaly is a cyber breach, human error, or agentic memory poisoning—and decide whether to trip a Nacra VOID lockout (halting automated workflows).",
        "**Inject 3 (T+36h — Rung 5/6 Compound Escalation & Vendor Lock-In):** A submarine cable cut degrades international cloud latency by 600% while the foreign cloud provider demands emergency liability waivers. Blue Cell must execute a sovereign fallback onto local vernacular edge SLMs, deploy boosted civic prebunking, and brief parliament without crossing into domestic censorship.",
        "**Debrief Rubric (25 min):** White Cell scores Blue Cell across five criteria: (1) Speed & evidentiary rigour of public attribution; (2) Preservation of human ratification over agentic workflows; (3) Continuity of vernacular sense-making under degraded connectivity; (4) Legal proportionality under IHL/domestic law; and (5) Concrete 2027 budget reallocations mapped to Figure 23."
    ], border_col=CRIMSON))

    # --- PART XII: GLOSSARY ---
    story.append(PageBreak())
    story.append(Paragraph("Part XII: Glossary of Core Concepts &amp; KSCCN Terminology", ST_H1))
    gloss = [
        ("Agentic Programmability", "The shift from persuading human audiences to hijacking persistent memories, retrieval pipelines, and tool-execution protocols of autonomous AI mediators."),
        ("C2PA v2.4 (Coalition for Content Provenance and Authenticity)", "Open cryptographic standard embedding tamper-evident origin and edit manifests into digital media, enforceable under EU AI Act Art. 50."),
        ("Cognitive Debt", "Cumulative erosion of human critical reasoning, memory encoding, and independent orientation caused by chronic unguarded offloading to generative AI."),
        ("Constitutive Invisibility", "Doctrinal blind spot in which alliances recognise cognitive threats rhetorically yet lack dedicated budget lines, force structure, or attribution authorities."),
        ("Data Marauders", "Trans-sovereign commercial AI and platform oligopolies extracting cognitive rent and shaping epistemic defaults beyond single-state territorial accountability."),
        ("Dual-Core Governed Palimpsest (DC-GP)", "KSCCN agentic architecture physically separating read-only external ingestion from policy-gated, cryptographically audited persistent memory writes."),
        ("Epistemic Frustration (H¹ Cohomology)", "Sheaf-theoretic diagnostic measuring structural incompatibility across overlapping local interpretive communities that prevents global consensus."),
        ("FIMI (Foreign Information Manipulation and Interference)", "Coordinated, intentional, non-illegal or illegal behaviour by foreign actors threatening democratic processes and strategic orientation (EEAS definition)."),
        ("Fluid Institutionalism", "KSCCN governance paradigm replacing rigid Weberian bureaucratic latency with modular, rehearsed, cryptographically verifiable institutional workflows."),
        ("Hybrid Epistemia", "Epistemic environment in which human judgment and stochastic AI retrieval/synthesis co-produce shared reality, creating consensus-hallucination risks."),
        ("Managed Interdependence", "Global South strategic posture combining selective frontier-AI engagement with sovereign edge SLMs, contractual exit rights, and zero-lock-in clauses."),
        ("MCP (Model Context Protocol) Tool Poisoning", "Attack vector embedding malicious hidden instructions inside third-party AI tool schemas to hijack agent execution across workflows (e.g. MCPTox)."),
        ("Nacra Epistemic Control Plane", "KSCCN six-verdict adjudication layer enforcing automated STALE and VOID execution lockouts whenever cryptographic provenance or geo-temporal checks fail."),
        ("Neurorights", "Emerging international legal and ethical protections covering mental privacy, cognitive liberty, and psychological continuity against non-consensual neural decoding."),
        ("OWASP ASI06 (Memory & Context Poisoning)", "Top-tier agentic security risk class covering persistent cross-session corruption of AI agent memory stores (e.g. MINJA, AgentPoison)."),
        ("Post-IP Geo-Temporal Distance Bounding", "Layer-1 physical-layer verification binding digital provenance to optical/terrestrial timing (e.g. White Rabbit) and cryptographic spacetime proofs."),
        ("Pravda Network / LLM Grooming", "Industrialised multilingual content-farm flooding engineered to saturate web crawls and hijack retrieval-augmented generation (RAG) outputs."),
        ("Reflexive Control", "Soviet-originated Russian strategic doctrine of conveying specially prepared information to induce an adversary to voluntarily choose a predetermined course."),
        ("Reserve of Humanity", "KSCCN constitutional invariant protecting non-delegable human moral agency, civic pluralism, and unmediated developmental space for children."),
        ("Subword Token Tax 2.0", "Structural compute and context-window penalty imposed on non-Latin scripts by English-centric subword tokenisers, scaling quadratically (P²) in self-attention."),
    ]
    for term, defn in gloss:
        story.append(Paragraph(f"<b>{xml_esc(term)}:</b> {format_math_and_inline(defn)}", ST_REF))

    # --- PART XIII: REFERENCES & FURTHER SOURCES CONSULTED ---
    story.append(Spacer(1, 8))
    story.append(Paragraph("Part XIII: Consolidated References &amp; Further Sources Consulted", ST_H1))
    story.append(Paragraph("13.1 Primary Empirical, Multilateral &amp; Peer-Reviewed References (Harvard Style)", ST_H2))
    refs = [
        "AfricaNLP (2026) Parallel-Corpus Tokenisation and Cross-Lingual Red-Teaming Audits of Low-Resource African Languages. AfricaNLP Workshop Proceedings.",
        "Bastani, H. et al. (2025) 'Generative AI Can Harm Learning', Proceedings of the National Academy of Sciences (PNAS), 122(29).",
        "Bradshaw, S., Bailey, H. and Howard, P.N. (2021) Industrialized Disinformation: 2020 Global Inventory of Organized Social Media Manipulation. Oxford: Oxford Internet Institute.",
        "California Legislative Information (2024/2026) Senate Bill 942: California AI Transparency Act (compliance effective 2 December 2026).",
        "Common Sense Media (2025) Talk, Trust, and Trade-Offs: How and Why Teens Use AI Companions. San Francisco: Common Sense Media.",
        "Diel, A. et al. (2025) Human Detection of Synthetic Media: A Meta-Analysis (N = 86,155). Preprint / Peer-Reviewed Synthesis.",
        "European External Action Service (EEAS) (2026) 4th EEAS Report on Foreign Information Manipulation and Interference Threats. Brussels: EEAS, March 2026.",
        "European Union (2022–2024) Regulation (EU) 2022/2065 (Digital Services Act); Regulation (EU) 2024/1689 (AI Act, Art. 50 effective 2 August 2026); Regulation (EU) 2023/2854 (Data Act, switching-fee ban effective 12 January 2027).",
        "Hackenburg, K. et al. (2025) 'The Levers of Political Persuasion with Conversational AI', Science, December 2025.",
        "International Committee of the Red Cross (ICRC) (2026) Legal and Ethical Assessment of Combatant Neuroenhancement under International Humanitarian Law. Geneva: ICRC, February 2026.",
        "International Telecommunication Union (ITU) (2026) Measuring Digital Development: Facts and Figures 2026. Geneva: ITU, 3 November 2026.",
        "Mamun, S.M. (2026a) Ten Mega Trends in Modern Warcraft for 2027. KSC / KSCCN Working Paper. DOI: 10.5281/zenodo.25819033.",
        "Mamun, S.M. (2026b) Ten Mega Predictions for Technology in 2027. KSC / KSCCN Working Paper. DOI: 10.5281/zenodo.25754688.",
        "Mamun, S.M. (2026c) The Neural Age: Sovereign Space for the Child and Bio-Psychosocial Governance. KSC / KSCCN Working Paper. DOI: 10.5281/zenodo.25755330.",
        "NATO Allied Command Transformation (ACT) & NATO StratCom COE (2025–2026) Cognitive Warfare Concept &amp; Strategic Communications Threat Briefings. Norfolk / Riga.",
        "National Security Agency (NSA) (2024–2026) Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) Transition Timeline (1 January 2027 gate).",
        "OWASP (2026) Top 10 for Agentic AI Applications (ASI06: Memory & Context Poisoning). OWASP Foundation.",
        "Reuters Institute for the Study of Journalism (2026) Digital News Report 2026 (48 Markets). Oxford: University of Oxford, 16 June 2026.",
        "Somide, O. (2026) The African Language Tax: Subword Tokenisation, Quadratic Attention Penalties, and Cross-Lingual Alignment. arXiv:2606.24460.",
        "Stanford Institute for Human-Centered AI (HAI) (2026) AI Index Report 2026. Stanford, CA: Stanford University, April 2026.",
        "Sumsub (2026) Identity Fraud Report 2026–2027: Deepfake Divergence and the AI-Agent Oversight Gap. Released 17 November 2026.",
        "Taiwan National Security Bureau (NSB) (2026) Annual Analysis of Cognitive Warfare and Hostile Information Operations in 2025. Taipei, January 2026.",
        "UNESCO (2025) Recommendation on the Ethics of Neurotechnology. Paris: UNESCO, November 2025.",
    ]
    for r in refs: story.append(Paragraph(format_math_and_inline(r), ST_REF))

    story.append(Paragraph("13.2 Further Sources Consulted (Uncited Background Works)", ST_H2))
    further = [
        "Boyd, J.R. (1987) A Discourse on Winning and Losing. Air University Library, Maxwell AFB.",
        "Kahn, H. (1965) On Escalation: Metaphors and Scenarios. New York: Praeger.",
        "OECD.AI Policy Observatory (2026) Global AI Governance and Incident Monitoring Portal.",
        "Swedish Psychological Defence Agency (Myndigheten för psykologiskt försvar, MPA) (2025–2026) Annual Threat & Resilience Assessments.",
    ]
    for r in further: story.append(Paragraph(format_math_and_inline(r), ST_REF))

    # Header / Footer
    def hf(canvas, doc):
        canvas.saveState()
        canvas.setFont("DVS", 7.5); canvas.setFillColor(MUTED)
        if doc.page > 1:
            canvas.drawString(ML, H - 12*mm, "KSC / KSCCN  ·  Cognitive Warfare in 2027 (Dr Syed Muntasir Mamun)")
            canvas.drawRightString(W - MR, H - 12*mm, f"DOI: {DOI}")
            canvas.setStrokeColor(RULE); canvas.setLineWidth(0.5)
            canvas.line(ML, H - 13.5*mm, W - MR, H - 13.5*mm)
        canvas.setStrokeColor(RULE); canvas.setLineWidth(0.5)
        canvas.line(ML, 13.5*mm, W - MR, 13.5*mm)
        canvas.drawString(ML, 9.5*mm, "Personal academic views  ·  ORCID: 0000-0001-6845-2853  ·  31 December 2026")
        canvas.drawRightString(W - MR, 9.5*mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(OUT_PDF, pagesize=A4, leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                            title="Cognitive Warfare in 2027: Sovereign Orientation, Agentic Programmability, and the Post-Westphalian Architecture of Sense-Making",
                            author="Dr Syed Muntasir Mamun (ORCID: 0000-0001-6845-2853)",
                            subject="KSC / KSCCN Working Paper — Cognitive Warfare, Sovereign AI, Agentic Security, Strategic Studies")
    doc.build(story, onFirstPage=hf, onLaterPages=hf)
    print("Built PDF:", OUT_PDF, os.path.getsize(OUT_PDF), "bytes | Tables:", tbl_counter + 5, "| Inserted fig groups:", len(inserted_subs))

if __name__ == "__main__":
    build()