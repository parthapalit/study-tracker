"""
Generate AP Calculus AB Study Guide PDF.
Output: docs/AP_CALCULUS_AB_STUDY_GUIDE.pdf
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.platypus.flowables import HRFlowable
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "AP_CALCULUS_AB_STUDY_GUIDE.pdf")

# ── Palette ───────────────────────────────────────────────────────────────────
NAVY    = colors.HexColor("#1e3a5f")
BLUE    = colors.HexColor("#2563eb")
INDIGO  = colors.HexColor("#4f46e5")
TEAL    = colors.HexColor("#0d9488")
GREEN   = colors.HexColor("#16a34a")
AMBER   = colors.HexColor("#d97706")
RED     = colors.HexColor("#dc2626")
SLATE   = colors.HexColor("#475569")
LIGHT   = colors.HexColor("#f1f5f9")
WHITE   = colors.white
BLACK   = colors.HexColor("#0f172a")

# ── Styles ────────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def style(name, parent="Normal", **kw):
    s = ParagraphStyle(name, parent=base[parent], **kw)
    return s

S = {
    "cover_title":  style("cover_title",  "Title",   fontSize=32, textColor=WHITE,   leading=40, alignment=TA_CENTER, spaceAfter=8),
    "cover_sub":    style("cover_sub",    "Normal",  fontSize=14, textColor=colors.HexColor("#cbd5e1"), leading=20, alignment=TA_CENTER, spaceAfter=4),
    "cover_tag":    style("cover_tag",    "Normal",  fontSize=11, textColor=colors.HexColor("#94a3b8"), alignment=TA_CENTER),

    "h1":           style("h1",           "Heading1", fontSize=18, textColor=NAVY,   leading=24, spaceBefore=18, spaceAfter=6, fontName="Helvetica-Bold"),
    "h2":           style("h2",           "Heading2", fontSize=13, textColor=BLUE,   leading=18, spaceBefore=14, spaceAfter=4, fontName="Helvetica-Bold"),
    "h3":           style("h3",           "Heading3", fontSize=11, textColor=INDIGO, leading=15, spaceBefore=10, spaceAfter=3, fontName="Helvetica-Bold"),

    "body":         style("body",         "Normal",  fontSize=9.5, textColor=BLACK,  leading=14, spaceAfter=4),
    "note":         style("note",         "Normal",  fontSize=8.5, textColor=SLATE,  leading=13, spaceAfter=3),
    "link":         style("link",         "Normal",  fontSize=9,   textColor=BLUE,   leading=13, spaceAfter=2),
    "warn":         style("warn",         "Normal",  fontSize=9,   textColor=AMBER,  leading=13, spaceAfter=4, fontName="Helvetica-Bold"),

    "q_easy":       style("q_easy",       "Normal",  fontSize=9,   textColor=colors.HexColor("#166534"), leading=13, spaceAfter=2, leftIndent=12),
    "q_med":        style("q_med",        "Normal",  fontSize=9,   textColor=colors.HexColor("#1e40af"), leading=13, spaceAfter=2, leftIndent=12),
    "q_hard":       style("q_hard",       "Normal",  fontSize=9,   textColor=colors.HexColor("#9f1239"), leading=13, spaceAfter=2, leftIndent=12),
    "q_label":      style("q_label",      "Normal",  fontSize=7.5, textColor=SLATE,  leading=11, spaceAfter=1, leftIndent=12, fontName="Helvetica-Oblique"),

    "toc_entry":    style("toc_entry",    "Normal",  fontSize=10,  textColor=NAVY,   leading=16, spaceAfter=2),
    "phase_tag":    style("phase_tag",    "Normal",  fontSize=8,   textColor=WHITE,  leading=10, alignment=TA_CENTER),
    "bullet":       style("bullet",       "Normal",  fontSize=9.5, textColor=BLACK,  leading=14, spaceAfter=3, leftIndent=16, bulletIndent=6),
}

# ── Helpers ───────────────────────────────────────────────────────────────────
def hr(color=LIGHT, thickness=1):
    return HRFlowable(width="100%", thickness=thickness, color=color, spaceAfter=6, spaceBefore=4)

def sp(h=6):
    return Spacer(1, h)

def p(text, s="body"):
    return Paragraph(text, S[s])

def bullet_item(text):
    return Paragraph(f"<bullet>&bull;</bullet> {text}", S["bullet"])

def link(url, label=None):
    label = label or url
    return Paragraph(f'<link href="{url}" color="#2563eb">→ {label}</link>', S["link"])

def phase_badge(num, label, color=BLUE):
    data = [[Paragraph(f"PHASE {num}", S["phase_tag"]), Paragraph(label, S["phase_tag"])]]
    t = Table(data, colWidths=[0.7*inch, 4.5*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,0), color),
        ("BACKGROUND", (1,0), (1,0), colors.HexColor("#dbeafe")),
        ("TEXTCOLOR",  (1,0), (1,0), NAVY),
        ("FONTNAME",   (0,0), (-1,-1), "Helvetica-Bold"),
        ("FONTSIZE",   (0,0), (-1,-1), 9),
        ("ALIGN",      (0,0), (-1,-1), "CENTER"),
        ("VALIGN",     (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING",(0,0),(-1,-1), 6),
        ("RIGHTPADDING",(0,0),(-1,-1), 6),
        ("ROUNDEDCORNERS",(0,0),(-1,-1), 4),
    ]))
    return t

def resource_table(rows):
    """rows: list of (icon, name, url, desc)"""
    data = [["", "Resource", "Link", "Best For"]]
    for icon, name, url, desc in rows:
        data.append([
            icon,
            Paragraph(f"<b>{name}</b>", S["note"]),
            Paragraph(f'<link href="{url}" color="#2563eb">{url.replace("https://","").split("/")[0]}</link>', S["note"]),
            Paragraph(desc, S["note"]),
        ])
    t = Table(data, colWidths=[0.25*inch, 1.55*inch, 1.65*inch, 2.8*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0),  NAVY),
        ("TEXTCOLOR",     (0,0), (-1,0),  WHITE),
        ("FONTNAME",      (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,0),  8),
        ("ALIGN",         (0,0), (-1,0),  "CENTER"),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, colors.HexColor("#f8fafc")]),
        ("FONTSIZE",      (0,1), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 5),
        ("RIGHTPADDING",  (0,0), (-1,-1), 5),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("ROUNDEDCORNERS",(0,0), (-1,-1), 3),
    ]))
    return t

def practice_block(easy, medium, hard):
    items = []
    items.append(p("Practice Questions", "h3"))
    items.append(p("EASY — build fluency", "q_label"))
    for i, q in enumerate(easy, 1):
        items.append(p(f"{i}. {q}", "q_easy"))
    items.append(sp(4))
    items.append(p("MEDIUM — apply concepts", "q_label"))
    for i, q in enumerate(medium, 1):
        items.append(p(f"{i}. {q}", "q_med"))
    items.append(sp(4))
    items.append(p("HARD / AP-style", "q_label"))
    for i, q in enumerate(hard, 1):
        items.append(p(f"{i}. {q}", "q_hard"))
    return items

def topic_bullets(items):
    return [bullet_item(it) for it in items]

# ── Page templates ────────────────────────────────────────────────────────────
def on_page(canvas, doc):
    w, h = letter
    canvas.saveState()
    # Footer bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, w, 0.35*inch, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(0.5*inch, 0.12*inch, "AP Calculus AB Study Guide  |  MHS Magnet High School  |  2026–2027")
    canvas.drawRightString(w - 0.5*inch, 0.12*inch, f"Page {doc.page}")
    # Top accent line
    canvas.setFillColor(BLUE)
    canvas.rect(0, h - 0.08*inch, w, 0.08*inch, fill=1, stroke=0)
    canvas.restoreState()

def on_first_page(canvas, doc):
    pass  # Cover page handles its own background

# ── Content ───────────────────────────────────────────────────────────────────
def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=letter,
        leftMargin=0.65*inch, rightMargin=0.65*inch,
        topMargin=0.7*inch,   bottomMargin=0.6*inch,
        title="AP Calculus AB Study Guide",
        author="MHS Study Tracker",
        subject="AP Calculus AB — Complete Resource Guide 2026-2027",
    )

    story = []

    # ══ COVER PAGE ════════════════════════════════════════════════════════════
    # Blue cover background via a colored table
    cover_data = [[
        Paragraph("AP CALCULUS AB", S["cover_title"]),
    ]]
    cover = Table([[
        Paragraph("<br/><br/>", S["cover_title"]),
        Paragraph("AP CALCULUS<br/>STUDY GUIDE", S["cover_title"]),
        Paragraph("MHS Magnet High School<br/>Course #04_4002_999", S["cover_sub"]),
        Paragraph("Prerequisites → Foundations → Core → Advanced → Exam Prep", S["cover_tag"]),
        Paragraph("2026 – 2027  |  AP Calculus I/AB", S["cover_tag"]),
        Paragraph("<br/><br/><br/>", S["cover_tag"]),
    ]], colWidths=[6.2*inch])
    cover.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), NAVY),
        ("ALIGN",         (0,0), (-1,-1), "CENTER"),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,-1), 18),
        ("BOTTOMPADDING", (0,0), (-1,-1), 18),
        ("ROUNDEDCORNERS",(0,0), (-1,-1), 8),
    ]))
    story.append(sp(60))
    story.append(cover)
    story.append(sp(24))

    # Quick-start box
    qs_data = [
        [Paragraph("<b>How to use this guide</b>", S["h3"])],
        [Paragraph("Work through phases in order. Each phase includes: topics covered, where to learn them (with links), and practice questions from easy to AP-exam hard. Do NOT skip Phase 0.", S["body"])],
        [Paragraph("<b>Sequence:</b>  Phase 0 (Pre-Calc Review)  →  Phase 1 (Limits)  →  Phase 2 (Derivative Rules)  →  Phase 3 (Derivative Apps)  →  Phase 4 (Integration)  →  Phase 5 (Integral Apps)  →  Phase 6 (Diff Equations)  →  Phase 7 (Exam Prep)", S["note"])],
    ]
    qs = Table([[row[0]] for row in qs_data], colWidths=[6.2*inch])
    qs.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), colors.HexColor("#eff6ff")),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING",   (0,0), (-1,-1), 14),
        ("RIGHTPADDING",  (0,0), (-1,-1), 14),
        ("GRID",          (0,0), (-1,-1), 0, WHITE),
        ("LINEBEFORE",    (0,0), (0,-1), 4, BLUE),
        ("ROUNDEDCORNERS",(0,0), (-1,-1), 4),
    ]))
    story.append(qs)
    story.append(PageBreak())

    # ══ TABLE OF CONTENTS ════════════════════════════════════════════════════
    story.append(p("Table of Contents", "h1"))
    story.append(hr(NAVY, 2))
    toc = [
        ("Phase 0", "Prerequisites — Functions, Trig, Logs, Exponentials"),
        ("Phase 1", "Limits and Continuity"),
        ("Phase 2", "Differentiation — Rules and Techniques"),
        ("Phase 3", "Applications of Derivatives"),
        ("Phase 4", "Integration — Definition, FTC, and Techniques"),
        ("Phase 5", "Applications of Integration"),
        ("Phase 6", "Differential Equations and Slope Fields"),
        ("Phase 7", "AP Exam Preparation"),
        ("Appendix", "All Resources Quick Reference | Weekly Routine | TI-84 Tips"),
    ]
    for phase, title in toc:
        story.append(p(f"<b>{phase}</b> &nbsp;&nbsp; {title}", "toc_entry"))
    story.append(PageBreak())

    # ══ PHASE 0 — PREREQUISITES ═══════════════════════════════════════════════
    story.append(phase_badge(0, "PREREQUISITES — Functions, Trig, Logs, Exponentials", TEAL))
    story.append(sp(8))
    story.append(p("Complete this BEFORE any calculus. Gaps here cause problems all year.", "warn"))
    story.append(p("Topics to Master", "h2"))
    story += topic_bullets([
        "Algebra: factoring, rational expressions, solving equations and inequalities",
        "Functions: domain/range, composition f(g(x)), inverses, piecewise, transformations (shifts, reflections, stretches)",
        "Exponentials: e<super>x</super>, growth/decay, solving exponential equations",
        "Logarithms: laws of logs, ln(x), change of base, solving log equations",
        "Trigonometry: unit circle (all quadrants), sin/cos/tan/csc/sec/cot, radian measure, trig identities",
        "Polynomial and Rational Functions: end behavior, vertical/horizontal asymptotes, holes",
    ])
    story.append(sp(8))
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("📐", "Khan Academy Precalculus",    "https://www.khanacademy.org/math/precalculus",                               "Functions, trig, logs — full structured course"),
        ("📐", "Khan Academy Trigonometry",   "https://www.khanacademy.org/math/trigonometry",                              "Unit circle, identities, radian measure"),
        ("📝", "Paul's Notes — Algebra/Trig", "https://tutorial.math.lamar.edu/Extras/AlgebraTrigReview/AlgebraTrigIntro.aspx", "Compact review — all prerequisite topics"),
        ("🎓", "Professor Leonard Precalc",   "https://www.youtube.com/@ProfessorLeonard",                                  "Full precalculus playlist — rigorous lecture style"),
        ("📊", "Desmos Graphing Calculator",  "https://www.desmos.com/calculator",                                          "Visualize every function — use throughout the course"),
    ]))
    story.append(sp(8))
    story += practice_block(
        easy=[
            "What is the domain of f(x) = sqrt(x - 3)?",
            "If f(x) = 2x + 1 and g(x) = x<super>2</super>, find f(g(2)).",
            "Convert 270 degrees to radians.",
            "Simplify: log<sub>2</sub>(8).",
        ],
        medium=[
            "Find the inverse of f(x) = (3x - 1) / (x + 2).",
            "Solve: ln(x) + ln(x - 2) = ln(3).",
            "Identify amplitude, period, and phase shift of y = -3sin(2x - pi/3) + 1.",
            "Solve: 2<super>(x+1)</super> = 32.",
            "Find all asymptotes and holes of f(x) = (x<super>2</super> - 4)/(x<super>2</super> - x - 2).",
        ],
        hard=[
            "Express log<sub>5</sub>(x<super>2</super>/y) in terms of log<sub>5</sub>(x) and log<sub>5</sub>(y).",
            "If g(f(x)) = x and f(2) = 5, find g(5) and explain your reasoning.",
            "Sketch f(x) = -2|x - 1| + 4. Find domain, range, and x-intercepts.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 1 — LIMITS ══════════════════════════════════════════════════════
    story.append(phase_badge(1, "LIMITS AND CONTINUITY  (AP Unit 1)", BLUE))
    story.append(sp(8))
    story.append(p("The language of calculus. Everything — derivatives, integrals, FTC — is defined using limits. Master this first.", "note"))
    story.append(p("Topics", "h2"))
    story += topic_bullets([
        "Intuitive and formal definition of a limit",
        "One-sided limits; when a limit Does Not Exist (DNE)",
        "Limit laws: sum, product, quotient, composition rules",
        "Algebraic techniques: factoring, rationalizing, conjugates, simplifying",
        "Special limit: lim(x->0) sin(x)/x = 1",
        "Squeeze Theorem and its applications",
        "Limits at infinity; horizontal asymptotes (leading term analysis)",
        "Continuity at a point: all 3 conditions must hold",
        "Types of discontinuity: removable (hole), jump, infinite",
        "Intermediate Value Theorem (IVT) — guarantees a zero on an interval",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("🎨", "3Blue1Brown Essence of Calculus",  "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", "Watch episodes 1-2 FIRST — visual intuition for limits"),
        ("📐", "Khan Academy — Limits (Unit 1)",    "https://www.khanacademy.org/math/ap-calculus-ab/ab-limits-new",              "Full unit with exercises and mastery check"),
        ("🎓", "Professor Leonard — Calc 1 Limits", "https://www.youtube.com/@ProfessorLeonard",                                  "Lectures 1-4 in Calculus 1 playlist — most thorough"),
        ("⚗️", "Organic Chemistry Tutor — Limits",  "https://www.youtube.com/watch?v=YNstP0ESndU",                                "Quick worked examples, every type of limit"),
        ("📝", "Paul's Notes — Limits",             "https://tutorial.math.lamar.edu/Classes/CalcI/limitsIntro.aspx",             "Written reference with practice problems"),
        ("🌐", "AP Classroom — Unit 1 Check",       "https://apclassroom.collegeboard.org",                                       "Official College Board progress check"),
    ]))
    story += practice_block(
        easy=[
            "Evaluate: lim(x->3) of (x<super>2</super> - 9)/(x - 3).",
            "Does lim(x->2) f(x) exist if the left limit = 4 and right limit = 5?  Explain.",
            "Find: lim(x->infinity) of 3/x.",
            "State the three conditions required for f to be continuous at x = a.",
        ],
        medium=[
            "Evaluate: lim(x->4) of (sqrt(x) - 2)/(x - 4).",
            "Find: lim(x->infinity) of (5x<super>2</super> - 3x + 1)/(2x<super>2</super> + 7).",
            "Classify all discontinuities of f(x) = (x<super>2</super> - 4)/(x<super>2</super> - x - 2).",
            "Use IVT to show f(x) = x<super>3</super> - x - 1 has a root on [1, 2]. Show all work.",
        ],
        hard=[
            "Use the Squeeze Theorem: evaluate lim(x->0) x<super>2</super> * sin(1/x).  Justify each step.",
            "Evaluate: lim(x->0) (1 - cos x)/x<super>2</super>.  (Hint: Taylor or L'Hopital twice.)",
            "FRQ-style: Find constants a and b so that f(x) = {ax+2 if x<1;  b*x<super>2</super>+1 if x>=1} is continuous everywhere.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 2 — DERIVATIVE RULES ════════════════════════════════════════════
    story.append(phase_badge(2, "DIFFERENTIATION — RULES AND TECHNIQUES  (AP Units 2-3)", BLUE))
    story.append(sp(8))
    story.append(p("Unit 2 — Basic Rules", "h2"))
    story += topic_bullets([
        "Derivative as limit of difference quotient: f'(x) = lim(h->0) [f(x+h)-f(x)]/h",
        "Differentiability vs. continuity (differentiable => continuous; converse false)",
        "Power rule: d/dx(x<super>n</super>) = n*x<super>(n-1)</super>",
        "Sum/difference, constant multiple rules",
        "Derivatives of sin x, cos x, tan x, e<super>x</super>, ln x",
        "Higher-order derivatives: f'', f''', notation",
    ])
    story.append(p("Unit 3 — Advanced Rules", "h2"))
    story += topic_bullets([
        "Product rule: (uv)' = u'v + uv'",
        "Quotient rule: (u/v)' = (u'v - uv') / v<super>2</super>",
        "Chain rule: d/dx[f(g(x))] = f'(g(x)) * g'(x)  — most tested rule on AP exam",
        "Implicit differentiation: differentiate both sides, solve for dy/dx",
        "Derivatives of inverse trig: arcsin, arccos, arctan",
        "Logarithmic differentiation for functions of the form f(x)<super>g(x)</super>",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("🎨", "3Blue1Brown — Derivatives",       "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", "Episodes 3-4: derivative intuition (slope of tangent)"),
        ("📐", "Khan Academy — Differentiation",   "https://www.khanacademy.org/math/ap-calculus-ab/ab-differentiation-1-new", "Units 2 and 3 — all rules with exercises"),
        ("⚗️", "Org. Chem. Tutor — Chain Rule",   "https://www.youtube.com/watch?v=H-ybCx8gt-8",                             "Best single video for chain rule"),
        ("⚗️", "Org. Chem. Tutor — Implicit Diff","https://www.youtube.com/watch?v=qb10a2N5Bj0",                             "Clear walkthrough with many examples"),
        ("📝", "Paul's Notes — Differentiation",   "https://tutorial.math.lamar.edu/Classes/CalcI/DerivativeIntro.aspx",      "Full written reference with practice"),
        ("⚡", "blackpenredpen",                   "https://www.youtube.com/@blackpenredpen",                                 "Fun problems; product/quotient/chain rule drills"),
    ]))
    story += practice_block(
        easy=[
            "Find f'(x) if f(x) = 7x<super>4</super> - 3x<super>2</super> + 5x - 2.",
            "Differentiate: g(x) = sqrt(x) + 1/x<super>2</super>.",
            "Find d/dx(sin x + e<super>x</super>).",
            "What is d/dx(ln x)?",
        ],
        medium=[
            "Differentiate: h(x) = x<super>2</super> * cos(x) using the product rule.",
            "Differentiate using quotient rule: f(x) = (x<super>2</super> + 1)/(x - 3).",
            "Find f'(x) for f(x) = sin(3x<super>2</super> + 1) using the chain rule.",
            "Find dy/dx by implicit differentiation: x<super>2</super> + y<super>2</super> = 25.",
            "Differentiate: y = ln(x<super>3</super> * e<super>(2x)</super>).  Simplify first.",
        ],
        hard=[
            "Find the equation of the tangent line to x<super>2</super>y + y<super>3</super> = 9 at (2, 1).",
            "Use logarithmic differentiation to find f'(x) if f(x) = (sin x)<super>x</super>.",
            "Find d/dx[arctan(x<super>2</super>)] and simplify.",
            "FRQ-style: A particle moves with s(t) = t<super>3</super> - 6t<super>2</super> + 9t. Find when it is at rest and when it moves left.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 3 — DERIVATIVE APPLICATIONS ════════════════════════════════════
    story.append(phase_badge(3, "APPLICATIONS OF DERIVATIVES  (AP Units 4-5)", INDIGO))
    story.append(sp(8))
    story.append(p("Unit 4 — Contextual Applications", "h2"))
    story += topic_bullets([
        "Instantaneous vs. average rate of change",
        "Particle motion: position s(t), velocity v(t) = s'(t), acceleration a(t) = v'(t)",
        "Related rates: ladder, expanding circle, cone draining, shadow problems",
        "Linear approximation (local linearity): L(x) = f(a) + f'(a)(x-a)",
        "L'Hopital's Rule: if lim gives 0/0 or inf/inf, differentiate numerator and denominator",
    ])
    story.append(p("Unit 5 — Analytical Applications", "h2"))
    story += topic_bullets([
        "Extreme Value Theorem (EVT): continuous on [a,b] => absolute max and min exist",
        "Rolle's Theorem and Mean Value Theorem (MVT)",
        "Critical numbers: where f'(x) = 0 or f'(x) is undefined",
        "First derivative test: sign change of f' determines local max/min",
        "Second derivative test: f''(c) > 0 => local min; f''(c) < 0 => local max",
        "Concavity and inflection points: where f'' changes sign",
        "Curve sketching using f, f', f'' together",
        "Optimization: find absolute extrema; use closed interval method or first/second deriv test",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("🎨", "3Blue1Brown — Calculus Ep. 5",      "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", "Higher derivatives, visual intuition"),
        ("⚗️", "Org. Chem. Tutor — Related Rates",  "https://www.youtube.com/watch?v=I9mVUo-bhM8",                             "Most complete related rates video online"),
        ("⚗️", "Org. Chem. Tutor — Optimization",   "https://www.youtube.com/watch?v=nZB4DgOiTIc",                             "Step-by-step optimization with many examples"),
        ("⚗️", "Org. Chem. Tutor — Curve Sketching","https://www.youtube.com/watch?v=kIsJmMWA7WU",                             "Full curve sketching using f, f', f''"),
        ("📐", "Khan Academy — Applying Derivatives","https://www.khanacademy.org/math/ap-calculus-ab/ab-diff-analytical-applications-new","Units 4 and 5 structured practice"),
        ("🏆", "Albert.io — Derivative Applications","https://www.albert.io/ap-calculus-ab",                                    "AP-style practice questions"),
    ]))
    story += practice_block(
        easy=[
            "Find all critical numbers of f(x) = x<super>3</super> - 3x.",
            "On what intervals is f(x) = x<super>2</super> - 4x + 3 increasing?",
            "Apply the second derivative test at x=2 for f(x) = x<super>3</super> - 6x<super>2</super>.",
        ],
        medium=[
            "Find the absolute max and min of f(x) = x<super>3</super> - 3x on [-2, 2].",
            "Use MVT on f(x) = x<super>2</super> on [0, 3]. Find the guaranteed value of c.",
            "Evaluate using L'Hopital's Rule: lim(x->0) sin(x)/x.",
            "Find all inflection points of f(x) = x<super>4</super> - 6x<super>2</super>.",
        ],
        hard=[
            "Related rates: A ladder 10 ft long slides down a wall. The base moves out at 2 ft/sec. How fast is the top falling when the base is 6 ft from the wall?",
            "Optimization: Find the rectangle of maximum area inscribed in a circle of radius 5.",
            "Evaluate: lim(x->infinity) of x * e<super>(-x)</super>. Show all work.",
            "FRQ-style: Given a graph of f'(x), identify local max/min of f, intervals of concavity, and sketch a possible f.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 4 — INTEGRATION ═════════════════════════════════════════════════
    story.append(phase_badge(4, "INTEGRATION — DEFINITION, FTC, AND TECHNIQUES  (AP Unit 6)", TEAL))
    story.append(sp(8))
    story += topic_bullets([
        "Antiderivatives and indefinite integrals; basic rules (power, trig, e<super>x</super>, 1/x)",
        "Riemann sums: left, right, midpoint, and trapezoidal approximations",
        "Definite integral as signed area under a curve",
        "Properties of definite integrals (additivity, reversing limits, etc.)",
        "FTC Part 1: d/dx [integral from a to x of f(t)dt] = f(x)  (with chain rule extension)",
        "FTC Part 2: integral from a to b of f(x)dx = F(b) - F(a)  where F'=f",
        "Net change theorem: integral of rate of change = total change",
        "u-substitution (change of variables): most important integration technique for AB",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("🎨", "3Blue1Brown — FTC (Ep. 7-8)",      "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", "BEST visual explanation of FTC — watch before Khan"),
        ("🎓", "Professor Leonard — Integration",   "https://www.youtube.com/@ProfessorLeonard",                                 "Full rigorous treatment of Riemann sums and FTC"),
        ("📐", "Khan Academy — Integration",        "https://www.khanacademy.org/math/ap-calculus-ab/ab-integration-new",       "Full Unit 6 — exercises and mastery check"),
        ("⚗️", "Org. Chem. Tutor — u-sub",         "https://www.youtube.com/watch?v=sdYdnpYn-1o",                              "30+ worked u-substitution examples"),
        ("⚗️", "Org. Chem. Tutor — FTC",           "https://www.youtube.com/watch?v=xRspb-iev-g",                              "Both parts of FTC with applications"),
        ("📊", "Desmos — Riemann Sums",             "https://www.desmos.com/calculator/tgyr42ezjq",                             "Animate Riemann sums and see convergence"),
    ]))
    story += practice_block(
        easy=[
            "Find: integral of (3x<super>2</super> + 2x - 5) dx.",
            "Evaluate: integral from 0 to 2 of 2x dx.",
            "Find: integral of cos(x) dx.",
            "What does FTC Part 2 say?  Write the formula.",
        ],
        medium=[
            "Use u-substitution: integral of 2x * cos(x<super>2</super>) dx.",
            "Evaluate: integral from 0 to pi/2 of sin(x) dx.",
            "Approximate integral from 1 to 3 of x<super>2</super> dx using 4 left-hand rectangles.",
            "Find: d/dx [integral from 2 to x^3 of sin(t) dt].  Apply chain rule.",
        ],
        hard=[
            "Evaluate: integral of x * e<super>(x^2)</super> dx using u-substitution.",
            "If F(x) = integral from 0 to x of (t<super>2</super> - 3t + 2)dt, find all x where F has a local minimum.",
            "Trapezoidal rule: approximate integral from 0 to 3 of f(x)dx if f(0)=1, f(1)=3, f(2)=2, f(3)=5 with n=3.",
            "Evaluate: integral from -2 to 2 of |x| dx.  (Split at x=0.)",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 5 — INTEGRATION APPLICATIONS ═══════════════════════════════════
    story.append(phase_badge(5, "APPLICATIONS OF INTEGRATION  (AP Unit 8)", TEAL))
    story.append(sp(8))
    story += topic_bullets([
        "Area between two curves: integral of [f(x) - g(x)] dx on [a,b] where f >= g",
        "Area with respect to y-axis: integrate with respect to y",
        "Average value of a function: (1/(b-a)) * integral from a to b of f(x)dx",
        "Accumulation problems and net change in context",
        "Particle motion: displacement vs. total distance traveled (use |v(t)|)",
        "Cross-sectional volumes (disk/washer method — intro level for AB)",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("📐", "Khan Academy — Applications",        "https://www.khanacademy.org/math/ap-calculus-ab/ab-applications-of-integration-new", "Full Unit 8 structured practice"),
        ("⚗️", "Org. Chem. Tutor — Area Between",   "https://www.youtube.com/watch?v=yDT_AvKRhKo",                              "Area between curves — many worked examples"),
        ("🎓", "Professor Leonard — Area & Volume",  "https://www.youtube.com/@ProfessorLeonard",                                 "Most rigorous treatment of area and volume"),
        ("🏆", "Albert.io — Integration Applications","https://www.albert.io/ap-calculus-ab",                                     "AP-style drilling — integration applications section"),
    ]))
    story += practice_block(
        easy=[
            "Find the average value of f(x) = x<super>2</super> on [0, 3].",
            "Set up the integral for the area between y = x<super>2</super> and y = x on [0, 1].  (Do not evaluate.)",
        ],
        medium=[
            "Find the area enclosed by y = x<super>2</super> and y = 2x.  (Find intersection points first.)",
            "A particle's velocity is v(t) = 3t<super>2</super> - 6t.  Find displacement from t=0 to t=3.",
            "Find the average value of f(x) = sin(x) on [0, pi].",
            "Find total distance traveled (not just displacement) for v(t) = t<super>2</super> - 4t + 3 on [0,3].",
        ],
        hard=[
            "Find the area between y = x<super>3</super> and y = x on [-1, 1].  Note: curves cross.",
            "FRQ-style: v(t) = t<super>2</super> - 4t + 3. Position at t=0 is x=2.  Find position at t=4.",
            "Set up (do not evaluate) the disk method integral for rotating y = sqrt(x) on [0,1] around the x-axis.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 6 — DIFF EQUATIONS ══════════════════════════════════════════════
    story.append(phase_badge(6, "DIFFERENTIAL EQUATIONS AND SLOPE FIELDS  (AP Unit 7)", INDIGO))
    story.append(sp(8))
    story += topic_bullets([
        "Verifying a solution to a differential equation by substitution",
        "Slope fields: sketch from dy/dx = f(x,y); identify equilibrium solutions",
        "Separable differential equations: separate variables, integrate both sides",
        "Initial value problems: find C using the given condition",
        "Exponential growth/decay: dP/dt = kP => P(t) = P<sub>0</sub> * e<super>(kt)</super>",
        "Half-life and doubling time formulas",
        "Logistic growth (conceptual understanding — less common on AB)",
    ])
    story.append(p("Resources", "h2"))
    story.append(resource_table([
        ("🎨", "3Blue1Brown — Diff. Equations",     "https://www.youtube.com/watch?v=p_di4Zn4wz4",                             "Great intuition-first video"),
        ("📐", "Khan Academy — Differential Eqs",   "https://www.khanacademy.org/math/ap-calculus-ab/ab-diff-equations-new",   "Full Unit 7 — slope fields, separable DEs"),
        ("⚗️", "Org. Chem. Tutor — Slope Fields",  "https://www.youtube.com/watch?v=y31yzQjrUjM",                             "Visual explanation of slope fields"),
        ("⚗️", "Org. Chem. Tutor — Separable DEs", "https://www.youtube.com/watch?v=GZRXGxz1Sfs",                             "Worked examples: separable DEs"),
    ]))
    story += practice_block(
        easy=[
            "Verify that y = 3e<super>(2x)</super> is a solution to dy/dx = 2y.",
            "A slope field shows dy/dx = y. What is the slope at the point (1, 2)?",
        ],
        medium=[
            "Solve the separable DE: dy/dx = xy.  Find the general solution.",
            "Population P grows at 5%/year from P(0) = 500.  Find P(t) and when P = 1000.",
            "Solve: dy/dx = (x<super>2</super> + 1)/y with y(0) = 2.  Find y(1).",
        ],
        hard=[
            "Radioactive substance: A(t) = A<sub>0</sub> * e<super>(-0.03t)</super>.  Find the half-life.  If 100 g remain after 20 yr, find A<sub>0</sub>.",
            "Solve dy/dx = 2xy, y(0) = 3.  Show full separation and integration steps.",
            "FRQ-style: Given a slope field for dy/dx = x - y, match it to its DE, sketch solution curve through (0, 1), and identify the long-run behavior.",
        ],
    )
    story.append(PageBreak())

    # ══ PHASE 7 — EXAM PREP ═══════════════════════════════════════════════════
    story.append(phase_badge(7, "AP EXAM PREPARATION", RED))
    story.append(sp(8))

    # Exam format table
    story.append(p("AP Exam Format", "h2"))
    exam_data = [
        ["Section", "Time", "Questions", "Notes"],
        ["MC Part A — No Calculator", "60 min", "30 questions", "Algebra, derivatives, integrals (no technology)"],
        ["MC Part B — Calculator",    "45 min", "15 questions", "Graphing calculator required"],
        ["FRQ Part A — Calculator",   "30 min", "2 questions",  "Show all work; justify reasoning"],
        ["FRQ Part B — No Calculator","60 min", "4 questions",  "Most conceptual FRQs here"],
    ]
    exam_t = Table(exam_data, colWidths=[1.6*inch, 0.75*inch, 1.1*inch, 2.75*inch])
    exam_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0),  RED),
        ("TEXTCOLOR",     (0,0), (-1,0),  WHITE),
        ("FONTNAME",      (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 8.5),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, colors.HexColor("#fff1f2")]),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ]))
    story.append(exam_t)
    story.append(sp(10))

    # 8-week plan
    story.append(p("8-Week Exam Prep Plan (April – May)", "h2"))
    plan_data = [
        ["Week", "Focus"],
        ["1", "Full diagnostic practice exam — identify your weakest 2 units"],
        ["2", "Limits + Derivatives MC drill (30 questions, timed)"],
        ["3", "Applications of Derivatives: 3 timed past FRQs"],
        ["4", "Integration MC + u-substitution speed drills"],
        ["5", "Integration Applications + Differential Equations FRQs"],
        ["6", "Full AB Practice Exam #1 (timed: 1h45m MC + 1h30m FRQ)"],
        ["7", "Review all errors; target bottom 2 units intensively"],
        ["8", "Full AB Practice Exam #2 + light review the day before"],
    ]
    plan_t = Table(plan_data, colWidths=[0.6*inch, 5.6*inch])
    plan_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), RED),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 8.5),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, colors.HexColor("#fff1f2")]),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("ALIGN",         (0,0), (0,-1), "CENTER"),
        ("FONTNAME",      (0,1), (0,-1), "Helvetica-Bold"),
    ]))
    story.append(plan_t)
    story.append(sp(10))

    story.append(p("Exam Preparation Resources", "h2"))
    story.append(resource_table([
        ("📋", "AP Past Free Response Questions", "https://apcentral.collegeboard.org/courses/ap-calculus-ab/exam/past-exam-questions", "FREE official FRQs with scoring guides back to 1998"),
        ("🌐", "AP Classroom",                   "https://apclassroom.collegeboard.org",   "Official progress checks, AP Daily videos by unit"),
        ("🏆", "Albert.io — Full AB Course",     "https://www.albert.io/ap-calculus-ab",   "AP-style MC and FRQ — adaptive difficulty"),
        ("🌐", "Calc Medic",                     "https://www.calcmedic.com",               "Free daily lessons + practice sets by AP unit"),
        ("📝", "Barron's AP Calculus (book)",    "https://www.amazon.com",                  "Harder than real exam — excellent for magnet students targeting a 5"),
        ("📝", "Princeton Review AP Calc (book)","https://www.amazon.com",                  "Strategic test-taking approach with targeted drills"),
    ]))
    story.append(PageBreak())

    # ══ APPENDIX ══════════════════════════════════════════════════════════════
    story.append(p("Appendix A — All Resources Quick Reference", "h1"))
    story.append(hr(NAVY, 2))
    story.append(resource_table([
        ("🎨", "3Blue1Brown",              "https://www.youtube.com/@3blue1brown",             "Visual intuition — watch FIRST for every new topic"),
        ("🎓", "Professor Leonard",        "https://www.youtube.com/@ProfessorLeonard",        "Full college-level lectures — most complete free resource"),
        ("⚗️", "Organic Chemistry Tutor", "https://www.youtube.com/@TheOrganicChemistryTutor","Worked examples for every topic — great for practice"),
        ("⚡", "blackpenredpen",           "https://www.youtube.com/@blackpenredpen",          "Advanced problems, speed techniques, fun approach"),
        ("👩‍🏫","Krista King Math",         "https://www.youtube.com/@kristakingmath",          "Calm, methodical explanations — good for review"),
        ("📐", "Khan Academy AP Calc AB",  "https://www.khanacademy.org/math/ap-calculus-ab", "Free structured course — do the exercises, not just videos"),
        ("📝", "Paul's Online Math Notes", "https://tutorial.math.lamar.edu/Classes/CalcI/CalcI.aspx","Best free written reference — textbook quality"),
        ("📊", "Desmos",                   "https://www.desmos.com/calculator",                "Visualize everything: functions, derivatives, integrals"),
        ("🏆", "Albert.io",               "https://www.albert.io/ap-calculus-ab",             "AP-style practice — paid but worth it for exam prep"),
        ("🌐", "Calc Medic",              "https://www.calcmedic.com",                        "Free daily lesson plans and practice by unit"),
        ("📋", "AP Past FRQs",            "https://apcentral.collegeboard.org/courses/ap-calculus-ab/exam/past-exam-questions","Official exam questions — use from week 3 of school onward"),
        ("🌐", "AP Classroom",            "https://apclassroom.collegeboard.org",             "Official College Board progress checks and AP Daily"),
    ]))
    story.append(sp(16))

    story.append(p("Appendix B — Weekly Study Routine (During School Year)", "h1"))
    story.append(hr(NAVY, 2))
    routine_data = [
        ["Day", "Activity", "Time"],
        ["Monday",    "Watch concept video (3Blue1Brown or Prof. Leonard)",         "30 min"],
        ["Tuesday",   "Khan Academy exercises — aim for mastery level on the unit", "30 min"],
        ["Wednesday", "Organic Chemistry Tutor worked examples for same topic",      "30 min"],
        ["Thursday",  "Paul's Notes + 5 Albert.io practice problems",               "45 min"],
        ["Friday",    "One timed FRQ from past AP exam (15 min, then grade it)",    "20 min"],
        ["Saturday",  "Desmos exploration of the week's concept",                   "20 min"],
        ["Sunday",    "Review errors from the week; update notes",                  "20 min"],
    ]
    r_t = Table(routine_data, colWidths=[1.0*inch, 3.9*inch, 1.3*inch])
    r_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), NAVY),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, LIGHT]),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(r_t)
    story.append(p("Total: ~3.5 hours/week — matches MHS expectation for outside-class AP work.", "note"))
    story.append(sp(16))

    story.append(p("Appendix C — TI-84 Calculator Reference", "h1"))
    story.append(hr(NAVY, 2))
    calc_data = [
        ["Function", "Keystrokes"],
        ["Numerical derivative at a point", "MATH → nDeriv(f(x), x, value)"],
        ["Definite integral",               "MATH → fnInt(f(x), x, a, b)"],
        ["Table of values",                 "2ND → TABLE"],
        ["Graph intersection",              "2ND → CALC → 5: intersect"],
        ["Local minimum",                   "2ND → CALC → 3: minimum"],
        ["Local maximum",                   "2ND → CALC → 4: maximum"],
        ["Zeros of a function",             "2ND → CALC → 2: zero"],
    ]
    c_t = Table(calc_data, colWidths=[2.5*inch, 3.7*inch])
    c_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), TEAL),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, colors.HexColor("#f0fdf4")]),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("FONTNAME",      (1,1), (1,-1), "Courier"),
    ]))
    story.append(c_t)
    story.append(sp(6))
    story.append(p("Warning: Section A (30 MC + FRQ Part B) is NO CALCULATOR. Practice mental estimation too.", "warn"))

    # ── Build ─────────────────────────────────────────────────────────────────
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"PDF created: {os.path.abspath(OUT)}")


if __name__ == "__main__":
    build()
