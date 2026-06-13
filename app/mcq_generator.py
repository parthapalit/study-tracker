"""
Template-based MCQ generator. No external API calls.
Generates 100+ questions per topic across difficulty levels 1-10.
"""
import random
from typing import List, Dict, Any

# ─────────────────────────────────────────────────────────────────────────────
# Question template format:
#   {"q": "...", "a": "...", "b": "...", "c": "...", "d": "...",
#    "ans": "A", "exp": "...", "tag": "...", "diff": int, "secs": int}
# ─────────────────────────────────────────────────────────────────────────────

def _q(q, a, b, c, d, ans, exp, tag, diff=3, secs=90):
    return {"question_text": q, "option_a": a, "option_b": b, "option_c": c,
            "option_d": d, "correct_answer": ans, "explanation": exp,
            "concept_tag": tag, "difficulty_level": diff, "estimated_seconds": secs}


# ─────────────────────────────────────────────────────────────────────────────
# MATH QUESTIONS
# ─────────────────────────────────────────────────────────────────────────────

MATH_ALGEBRA2 = [
    _q("What is the solution to 2x + 6 = 14?", "x = 4", "x = 10", "x = 3", "x = 5", "A",
       "2x = 14 - 6 = 8, so x = 4.", "linear equations", 1),
    _q("Solve for x: 3x - 9 = 0", "x = 3", "x = -3", "x = 9", "x = 0", "A",
       "3x = 9, x = 3.", "linear equations", 1),
    _q("Which is the slope-intercept form of a line?", "y = mx + b", "ax + by = c", "y - y₁ = m(x - x₁)", "x = a", "A",
       "y = mx + b is slope-intercept form where m is slope and b is y-intercept.", "linear equations", 1),
    _q("What is the y-intercept of y = 3x - 7?", "(0, -7)", "(0, 3)", "(-7, 0)", "(3, 0)", "A",
       "Set x = 0: y = -7. The y-intercept is (0, -7).", "linear equations", 2),
    _q("If f(x) = 2x² - 3x + 1, what is f(2)?", "3", "5", "7", "1", "A",
       "f(2) = 2(4) - 3(2) + 1 = 8 - 6 + 1 = 3.", "functions", 2),
    _q("Solve: x² - 5x + 6 = 0", "x = 2 and x = 3", "x = -2 and x = -3", "x = 1 and x = 6", "x = 5 and x = 1", "A",
       "Factor: (x-2)(x-3) = 0, so x = 2 or x = 3.", "quadratics", 2),
    _q("What is the discriminant of x² - 4x + 5?", "-4", "4", "36", "0", "A",
       "Discriminant = b² - 4ac = 16 - 20 = -4. No real roots.", "quadratics", 3),
    _q("Simplify: (2x³)(3x²)", "6x⁵", "5x⁶", "6x⁶", "5x⁵", "A",
       "Multiply coefficients: 2×3=6. Add exponents: 3+2=5. Result: 6x⁵.", "exponents", 2),
    _q("What is √(144)?", "12", "11", "13", "14", "A",
       "12 × 12 = 144.", "radicals", 1),
    _q("Simplify √(50)", "5√2", "10√5", "25√2", "2√25", "A",
       "√50 = √(25×2) = 5√2.", "radicals", 3),
    _q("What is log₂(8)?", "3", "2", "4", "8", "A",
       "2³ = 8, so log₂(8) = 3.", "logarithms", 3),
    _q("Evaluate log(100) (base 10)", "2", "10", "1", "100", "A",
       "10² = 100, so log₁₀(100) = 2.", "logarithms", 2),
    _q("What is log(1)?", "0", "1", "-1", "undefined", "A",
       "Any base raised to 0 = 1, so log(1) = 0.", "logarithms", 2),
    _q("Which rule states logₐ(MN) = logₐM + logₐN?", "Product rule", "Quotient rule", "Power rule", "Chain rule", "A",
       "The product rule of logarithms: log(MN) = log M + log N.", "logarithms", 3),
    _q("Solve: 2ˣ = 16", "x = 4", "x = 2", "x = 8", "x = 3", "A",
       "2⁴ = 16, so x = 4.", "exponential equations", 3),
    _q("Which of these represents a quadratic function?", "f(x) = x² + 3", "f(x) = 2x + 1", "f(x) = 1/x", "f(x) = √x", "A",
       "A quadratic has highest degree 2. f(x) = x² + 3 is the only option with x².", "functions", 1),
    _q("What is the vertex form of a quadratic?", "y = a(x-h)² + k", "y = ax² + bx + c", "y = mx + b", "y = a/x", "A",
       "Vertex form is y = a(x-h)² + k where (h,k) is the vertex.", "quadratics", 3),
    _q("Find the axis of symmetry for y = x² - 6x + 5", "x = 3", "x = -3", "x = 6", "x = 5", "A",
       "Axis of symmetry: x = -b/(2a) = 6/2 = 3.", "quadratics", 3),
    _q("What is the range of f(x) = x²?", "y ≥ 0", "all real numbers", "y ≤ 0", "y > 0", "A",
       "x² ≥ 0 for all real x, so range is [0, ∞).", "functions", 3),
    _q("Simplify: (x² - 9)/(x - 3)", "x + 3", "x - 3", "x² + 3", "1/(x-3)", "A",
       "x² - 9 = (x+3)(x-3). Divide by (x-3): result is (x+3), x ≠ 3.", "rational expressions", 4),
    _q("What is the sum of roots of x² - 5x + 6?", "5", "-5", "6", "-6", "A",
       "By Vieta's formulas, sum of roots = -b/a = 5.", "quadratics", 4),
    _q("Which transformation shifts y = x² up by 3?", "y = x² + 3", "y = (x+3)²", "y = 3x²", "y = x² - 3", "A",
       "Adding a constant outside the function shifts the graph vertically up.", "transformations", 3),
    _q("Solve the system: x + y = 5 and x - y = 1", "(3, 2)", "(2, 3)", "(4, 1)", "(1, 4)", "A",
       "Add equations: 2x = 6, x = 3. Then y = 5-3 = 2.", "systems of equations", 3),
    _q("What is 4^(3/2)?", "8", "6", "12", "16", "A",
       "4^(3/2) = (4^(1/2))³ = 2³ = 8.", "rational exponents", 4),
    _q("Simplify: (x³)/(x⁷)", "x⁻⁴", "x⁴", "x¹⁰", "x²¹", "A",
       "Subtract exponents: x^(3-7) = x^(-4).", "exponents", 3),
    _q("A quadratic has roots 2 and -5. Write it in standard form.",
       "x² + 3x - 10", "x² - 3x - 10", "x² + 3x + 10", "x² - 7x - 10", "A",
       "Sum of roots = -3 = -b/a; product = -10 = c/a. So x² + 3x - 10.", "quadratics", 5),
    _q("If log₃(x) = 4, what is x?", "81", "12", "64", "27", "A",
       "x = 3⁴ = 81.", "logarithms", 4),
    _q("What is the inverse of f(x) = 2x + 3?", "f⁻¹(x) = (x-3)/2", "f⁻¹(x) = (x+3)/2", "f⁻¹(x) = 2x - 3", "f⁻¹(x) = x/2 + 3", "A",
       "Swap x and y: x = 2y+3, solve for y: y = (x-3)/2.", "inverse functions", 5),
    _q("The half-life of a substance is 10 years. What fraction remains after 30 years?",
       "1/8", "1/4", "1/3", "1/6", "A",
       "30 years = 3 half-lives. (1/2)³ = 1/8.", "exponential decay", 5),
    _q("Solve: |2x - 4| = 6", "x = 5 or x = -1", "x = 5 or x = 1", "x = -5 or x = 1", "x = 5", "A",
       "2x-4=6 → x=5 or 2x-4=-6 → x=-1.", "absolute value", 4),
    _q("Which inequality is equivalent to |x - 3| < 5?", "-2 < x < 8", "-5 < x < 5", "x > 8", "x < -2", "A",
       "|x-3| < 5 means -5 < x-3 < 5, so -2 < x < 8.", "absolute value", 4),
    _q("What is the degree of the polynomial 4x⁵ - 3x² + 7?", "5", "4", "2", "7", "A",
       "The degree is the highest power: 5.", "polynomials", 2),
    _q("Factor: x² - 16", "(x+4)(x-4)", "(x-4)²", "(x+4)²", "(x-8)(x+2)", "A",
       "Difference of squares: a² - b² = (a+b)(a-b). x² - 16 = (x+4)(x-4).", "factoring", 2),
    _q("What is the remainder when x³ - 2x + 1 is divided by (x - 1)?",
       "0", "1", "-1", "2", "A",
       "By remainder theorem, sub x=1: 1 - 2 + 1 = 0.", "polynomials", 5),
    _q("Which of the following is NOT a function?", "x = y²", "y = x²", "y = √x", "y = |x|", "A",
       "x = y² fails the vertical line test (two y-values for x > 0).", "functions", 3),
    _q("Find all zeros of f(x) = x³ - x", "0, 1, -1", "0, 1", "1, -1", "0 only", "A",
       "x³ - x = x(x²-1) = x(x+1)(x-1). Zeros at 0, 1, -1.", "polynomials", 5),
    _q("What is the product of roots of 2x² - 8x + 6 = 0?", "3", "4", "6", "2", "A",
       "Product of roots = c/a = 6/2 = 3.", "quadratics", 5),
    _q("What is the domain of f(x) = √(x - 3)?", "x ≥ 3", "x > 3", "x ≤ 3", "all reals", "A",
       "The radicand must be ≥ 0: x - 3 ≥ 0, so x ≥ 3.", "domain and range", 4),
    _q("Simplify: (2√3)(4√3)", "24", "8√3", "8√9", "6√3", "A",
       "2×4=8; √3×√3=3; 8×3=24.", "radicals", 3),
    _q("A function is even if:", "f(-x) = f(x)", "f(-x) = -f(x)", "f(x) = f(x+1)", "f(x) > 0", "A",
       "Even functions are symmetric about the y-axis: f(-x) = f(x).", "functions", 4),
]

MATH_TRIG = [
    _q("What is sin(0°)?", "0", "1", "-1", "1/2", "A", "sin(0°) = 0.", "trig values", 1),
    _q("What is cos(90°)?", "0", "1", "-1", "1/2", "A", "cos(90°) = 0.", "trig values", 1),
    _q("What is tan(45°)?", "1", "0", "√2", "1/√2", "A", "tan(45°) = sin/cos = (√2/2)/(√2/2) = 1.", "trig values", 2),
    _q("In a right triangle, sin θ is defined as:", "opposite/hypotenuse", "adjacent/hypotenuse", "opposite/adjacent", "hypotenuse/opposite", "A",
       "SOH: Sin = Opposite over Hypotenuse.", "trig definitions", 1),
    _q("What is the period of y = sin(x)?", "2π", "π", "π/2", "4π", "A", "sin(x) repeats every 2π radians.", "trig graphs", 2),
    _q("Convert 180° to radians.", "π", "2π", "π/2", "3π/2", "A", "180° × (π/180) = π radians.", "radian measure", 2),
    _q("What is sin²θ + cos²θ?", "1", "0", "2", "sin(2θ)", "A", "Pythagorean identity: sin²θ + cos²θ = 1.", "trig identities", 2),
    _q("What is cos(60°)?", "1/2", "√3/2", "1", "√2/2", "A", "cos(60°) = 1/2 (30-60-90 triangle).", "trig values", 2),
    _q("Convert π/3 radians to degrees.", "60°", "30°", "45°", "90°", "A", "π/3 × (180/π) = 60°.", "radian measure", 2),
    _q("What is the amplitude of y = 3sin(x)?", "3", "1", "π", "6", "A", "Amplitude is |A| = 3.", "trig graphs", 3),
    _q("Which identity equals 1 + tan²θ?", "sec²θ", "csc²θ", "cos²θ", "cot²θ", "A", "1 + tan²θ = sec²θ (divide sin²+cos²=1 by cos²).", "trig identities", 4),
    _q("If sin θ = 0.6 and θ is in Q1, what is cos θ?", "0.8", "0.6", "0.4", "1.0", "A",
       "cos²θ = 1 - 0.36 = 0.64, cos θ = 0.8.", "Pythagorean identity", 4),
    _q("What is the range of y = sin(x)?", "[-1, 1]", "[0, 1]", "[-∞, ∞]", "[0, ∞]", "A",
       "Sine oscillates between -1 and 1.", "trig graphs", 2),
    _q("The Law of Cosines states: c² =", "a² + b² - 2ab cos C", "a² + b²", "a² - b² + 2ab cos C", "(a+b)²", "A",
       "c² = a² + b² - 2ab cos C generalizes the Pythagorean theorem.", "law of cosines", 5),
    _q("For which angle is tan θ undefined?", "90°", "0°", "45°", "180°", "A",
       "tan θ = sin/cos. At 90°, cos = 0, so tan is undefined.", "trig values", 3),
    _q("What does ASTC (All Students Take Calculus) tell us?", "Signs of trig functions per quadrant",
       "Trig function names", "Triangle rules", "Radian conversions", "A",
       "All (Q1): all positive; Students (Q2): sin+; Take (Q3): tan+; Calculus (Q4): cos+.", "quadrant signs", 3),
    _q("Simplify: sin(2θ) using double angle formula", "2sinθcosθ", "sin²θ - cos²θ", "2cos²θ - 1", "1 - 2sin²θ", "A",
       "sin(2θ) = 2sinθcosθ is the double angle formula.", "trig identities", 5),
    _q("A triangle has sides a=5, b=7 and angle C=60°. Find c².",
       "39", "74", "24", "25", "A",
       "c² = 25 + 49 - 2(5)(7)(0.5) = 74 - 35 = 39.", "law of cosines", 6),
    _q("What is arcsin(1)?", "90°", "0°", "180°", "45°", "A",
       "sin(90°) = 1, so arcsin(1) = 90° = π/2.", "inverse trig", 4),
    _q("The graph of y = cos(2x) has period:", "π", "2π", "π/2", "4π", "A",
       "Period = 2π/|B| = 2π/2 = π.", "trig graphs", 4),
]

MATH_PROB_STATS = [
    _q("What is the probability of rolling a 3 on a fair die?", "1/6", "1/3", "1/2", "3/6", "A",
       "One outcome out of six equally likely outcomes.", "basic probability", 1),
    _q("In a standard deck of 52 cards, what is P(Ace)?", "1/13", "1/52", "4/52", "1/4", "A",
       "4 aces / 52 cards = 1/13.", "basic probability", 1),
    _q("What is the mean of: 4, 8, 6, 10, 7?", "7", "6", "8", "7.5", "A",
       "(4+8+6+10+7)/5 = 35/5 = 7.", "statistics", 1),
    _q("What is the median of: 3, 7, 2, 9, 5?", "5", "3", "7", "2", "A",
       "Sorted: 2,3,5,7,9. Middle value = 5.", "statistics", 2),
    _q("Two independent events A and B: P(A∩B) =", "P(A)·P(B)", "P(A)+P(B)", "P(A)-P(B)", "P(A)/P(B)", "A",
       "For independent events, the multiplication rule: P(A∩B) = P(A)P(B).", "probability rules", 3),
    _q("How many ways can 5 people line up?", "120", "60", "24", "25", "A",
       "5! = 5×4×3×2×1 = 120 permutations.", "permutations", 3),
    _q("How many ways to choose 3 from 7 items (order doesn't matter)?", "35", "21", "42", "210", "A",
       "C(7,3) = 7!/(3!4!) = 35.", "combinations", 3),
    _q("The standard deviation measures:", "spread around the mean", "the average value", "the highest value", "the sum of all values", "A",
       "Standard deviation quantifies how spread out data values are from the mean.", "statistics", 3),
    _q("If P(A) = 0.3 and P(B) = 0.5 and they are mutually exclusive, P(A∪B) =",
       "0.8", "0.15", "0.2", "1.0", "A",
       "Mutually exclusive: P(A∪B) = P(A)+P(B) = 0.8.", "probability rules", 4),
    _q("A bag has 3 red and 7 blue balls. P(both red) when 2 drawn without replacement?",
       "1/15", "9/100", "3/10", "6/90", "A",
       "P = (3/10)(2/9) = 6/90 = 1/15.", "conditional probability", 5),
    _q("What is the expected value of a fair die roll?", "3.5", "3", "4", "2.5", "A",
       "E = (1+2+3+4+5+6)/6 = 21/6 = 3.5.", "expected value", 4),
    _q("In a normal distribution, what percent of data falls within 1 standard deviation of the mean?",
       "68%", "95%", "99.7%", "50%", "A",
       "The 68-95-99.7 rule: ~68% within ±1σ.", "normal distribution", 5),
    _q("The z-score formula is:", "z = (x-μ)/σ", "z = (μ-x)/σ", "z = x·σ", "z = x/μ", "A",
       "z-score tells how many standard deviations x is from the mean.", "normal distribution", 5),
]

MATH_CALCULUS = [
    _q("What is the limit of f(x) = 3x as x→2?", "6", "2", "3", "undefined", "A", "lim(3x) as x→2 = 3(2) = 6.", "limits", 3),
    _q("What is the derivative of f(x) = x³?", "3x²", "x²", "3x", "x⁴/4", "A",
       "Power rule: d/dx(xⁿ) = nxⁿ⁻¹. d/dx(x³) = 3x².", "derivatives", 4),
    _q("What is the derivative of a constant?", "0", "1", "the constant", "undefined", "A",
       "The derivative of any constant is 0.", "derivatives", 3),
    _q("What is ∫x dx?", "x²/2 + C", "x + C", "x²+ C", "2x + C", "A",
       "Power rule for integrals: ∫xⁿdx = xⁿ⁺¹/(n+1)+C. For n=1: x²/2+C.", "integrals", 4),
    _q("What does the Fundamental Theorem of Calculus connect?", "Differentiation and integration",
       "Limits and continuity", "Algebra and geometry", "Sequences and series", "A",
       "FTC shows that differentiation and integration are inverse operations.", "FTC", 5),
    _q("If f(x) = sin(x), then f'(x) =", "cos(x)", "-cos(x)", "sin(x)", "-sin(x)", "A",
       "The derivative of sin(x) is cos(x).", "trig derivatives", 4),
    _q("What is the derivative of eˣ?", "eˣ", "xeˣ⁻¹", "eˣ⁻¹", "ln(x)", "A",
       "eˣ is its own derivative — a unique and important property.", "exponential", 4),
    _q("The chain rule states that d/dx[f(g(x))] =", "f'(g(x))·g'(x)", "f'(x)·g'(x)", "f'(g(x))+g'(x)", "f(g'(x))", "A",
       "Chain rule: differentiate the outer function, multiply by inner derivative.", "chain rule", 6),
    _q("Find the critical points of f(x) = x³ - 3x.", "x = 1 and x = -1", "x = 0 only", "x = 3", "x = ±3", "A",
       "f'(x) = 3x²-3 = 0 → x² = 1 → x = ±1.", "critical points", 6),
    _q("∫₀² x dx =", "2", "4", "1", "3", "A",
       "[x²/2]₀² = 4/2 - 0 = 2.", "definite integrals", 5),
    _q("What does a negative second derivative at a critical point indicate?", "Local maximum",
       "Local minimum", "Inflection point", "Undefined", "A",
       "f''(x) < 0 at a critical point means concave down → local max.", "second derivative test", 7),
    _q("The derivative of ln(x) is:", "1/x", "ln(x)", "x·ln(x)", "e^x", "A",
       "d/dx(ln x) = 1/x for x > 0.", "logarithmic differentiation", 5),
    _q("What is the integral ∫ cos(x) dx?", "sin(x) + C", "-sin(x) + C", "cos(x) + C", "-cos(x) + C", "A",
       "∫cos(x)dx = sin(x) + C.", "trig integrals", 5),
    _q("L'Hôpital's rule applies when a limit gives:", "0/0 or ∞/∞", "0/∞", "a real number", "any form", "A",
       "L'Hôpital's rule resolves indeterminate forms 0/0 or ∞/∞ by differentiating numerator and denominator.", "limits", 7),
    _q("What is the area under y = x² from x=0 to x=3?", "9", "3", "27", "6", "A",
       "∫₀³ x² dx = [x³/3]₀³ = 27/3 = 9.", "definite integrals", 6),
    _q("If f(x) = x²·sin(x), find f'(x) using product rule.",
       "2x·sin(x) + x²·cos(x)", "2x·cos(x)", "x²·cos(x)", "sin(x) + x·cos(x)", "A",
       "Product rule: (uv)' = u'v + uv'. u=x², u'=2x; v=sin(x), v'=cos(x).", "product rule", 7),
    _q("A function is increasing when:", "f'(x) > 0", "f'(x) < 0", "f''(x) > 0", "f(x) > 0", "A",
       "Positive derivative means function is increasing.", "increasing/decreasing", 5),
    _q("The Intermediate Value Theorem guarantees that if f is continuous on [a,b] and f(a)<0<f(b), then:",
       "f has a root in (a,b)", "f is increasing on [a,b]", "f has a max at a", "f is differentiable", "A",
       "IVT: continuous function must pass through every value between f(a) and f(b).", "IVT", 7),
    _q("Find dy/dx by implicit differentiation: x² + y² = 25",
       "dy/dx = -x/y", "dy/dx = x/y", "dy/dx = -y/x", "dy/dx = 2x+2y", "A",
       "Differentiate: 2x + 2y(dy/dx) = 0 → dy/dx = -x/y.", "implicit differentiation", 8),
    _q("Taylor series for eˣ centered at 0 begins:", "1 + x + x²/2! + x³/3! + ...",
       "1 - x + x²/2! - ...", "x + x³/3! + ...", "1 + x²/2 + ...", "A",
       "eˣ = Σ xⁿ/n! = 1 + x + x²/2! + ...", "Taylor series", 9),
]

# ─────────────────────────────────────────────────────────────────────────────
# SCIENCE QUESTIONS
# ─────────────────────────────────────────────────────────────────────────────

CHEM_ATOMIC = [
    _q("How many protons does carbon have?", "6", "4", "8", "12", "A",
       "Carbon's atomic number is 6, meaning 6 protons.", "atomic structure", 1),
    _q("What is the charge of an electron?", "-1", "+1", "0", "+2", "A",
       "Electrons carry a negative charge of -1.", "atomic particles", 1),
    _q("What is the mass number of an atom?", "Protons + Neutrons", "Protons + Electrons", "Protons only", "Neutrons only", "A",
       "Mass number = protons + neutrons (electrons have negligible mass).", "atomic structure", 1),
    _q("Isotopes of an element have the same number of protons but different numbers of:", "Neutrons", "Electrons", "Protons", "Quarks", "A",
       "Isotopes: same atomic number (protons), different mass number (neutrons).", "isotopes", 2),
    _q("Which subatomic particle determines the element's identity?", "Proton", "Neutron", "Electron", "Quark", "A",
       "The number of protons (atomic number) defines what element it is.", "atomic number", 1),
    _q("In the Bohr model, electrons orbit the nucleus in:", "Fixed energy levels (shells)", "Random paths", "Elliptical spirals", "Straight lines", "A",
       "Bohr proposed electrons occupy discrete energy levels around the nucleus.", "Bohr model", 2),
    _q("What does the electron configuration 1s² 2s² 2p⁶ represent?", "Neon (Ne)", "Carbon (C)", "Oxygen (O)", "Nitrogen (N)", "A",
       "1s²2s²2p⁶ = 10 electrons = Neon (Z=10).", "electron configuration", 4),
    _q("Which quantum number describes the shape of an orbital?", "Angular momentum (l)", "Principal (n)", "Magnetic (mₗ)", "Spin (ms)", "A",
       "l=0: s orbital (sphere); l=1: p orbital (dumbbell); l=2: d orbital.", "quantum numbers", 5),
    _q("Hund's rule states:", "Each orbital gets one electron before any gets two",
       "Electrons fill lowest energy orbitals first", "Orbitals can hold 4 electrons", "Electrons pair up immediately", "A",
       "Hund's rule: maximize unpaired electrons in degenerate orbitals.", "electron filling rules", 4),
    _q("The Pauli Exclusion Principle states that no two electrons can have:", "The same four quantum numbers",
       "The same energy level", "The same spin", "The same orbital", "A",
       "Each electron has a unique set of quantum numbers.", "Pauli exclusion", 4),
    _q("What is the outermost electron shell called?", "Valence shell", "Core shell", "Inner shell", "K shell", "A",
       "Valence electrons in the outermost shell determine chemical properties.", "valence electrons", 2),
    _q("An atom with 11 protons, 12 neutrons and 10 electrons has:", "A +1 charge", "A -1 charge", "Neutral charge", "A +2 charge", "A",
       "11 protons - 10 electrons = +1 charge. This is Na⁺.", "ions", 3),
    _q("What is the wavelength-frequency relationship for light?", "c = λν", "E = mc²", "λ = hν", "E = λ/ν", "A",
       "Speed of light c = λ (wavelength) × ν (frequency).", "wave properties", 4),
    _q("The photoelectric effect demonstrated that light behaves as:", "Particles (photons)", "Only waves", "Neither waves nor particles", "Magnetic fields", "A",
       "Einstein showed light comes in discrete packets (photons) to explain the photoelectric effect.", "quantum theory", 5),
    _q("Effective nuclear charge (Zeff) increases as you move:", "Across a period (left to right)", "Down a group", "To the left", "Down and left", "A",
       "Across a period, protons increase while electrons are added to same shell → higher Zeff.", "periodic trends", 5),
]

CHEM_PERIODIC = [
    _q("Which group of elements is the most reactive metals?", "Group 1 (Alkali metals)", "Group 2", "Group 17", "Group 18", "A",
       "Alkali metals have 1 valence electron and are highly reactive.", "periodic table", 2),
    _q("Noble gases are unreactive because:", "They have full valence shells", "They are gases", "They have no mass", "They are radioactive", "A",
       "Full outer shells mean no tendency to gain/lose electrons.", "noble gases", 2),
    _q("Atomic radius generally decreases as you move:", "Across a period from left to right", "Down a group", "From right to left", "Down and right", "A",
       "More protons attract electrons closer → smaller radius across a period.", "periodic trends", 3),
    _q("Electronegativity is highest for:", "Fluorine (F)", "Oxygen (O)", "Nitrogen (N)", "Chlorine (Cl)", "A",
       "Fluorine has the highest electronegativity (3.98) on the Pauling scale.", "electronegativity", 3),
    _q("Which period contains elements with electrons in the 3rd shell?", "Period 3", "Period 1", "Period 2", "Period 4", "A",
       "Period 3 elements (Na to Ar) have outermost electrons in n=3 shell.", "periodic table", 2),
    _q("Ionization energy generally increases:", "Across a period and up a group", "Down a group and right", "Down and left", "Only down a group", "A",
       "More protons and less shielding → higher IE across period; smaller atoms up the group.", "ionization energy", 4),
    _q("What determines the chemical family (group) of an element?", "Number of valence electrons",
       "Atomic mass", "Number of neutrons", "Period number", "A",
       "Elements in same group have same number of valence electrons → similar properties.", "periodic table", 2),
    _q("Which element has the electron config [Ne]3s²3p⁴?", "Sulfur (S)", "Silicon (Si)", "Oxygen (O)", "Argon (Ar)", "A",
       "[Ne]=10e, +6 = 16 electrons = Sulfur (Z=16). 3s²3p⁴ has 6 valence e.", "electron configuration", 5),
    _q("Electron affinity is the energy released when:", "An electron is added to a neutral atom",
       "An electron is removed", "Two atoms bond", "An ion forms a crystal", "A",
       "EA = energy change when atom gains an electron to form an anion.", "electron affinity", 5),
]

CHEM_BONDING = [
    _q("Ionic bonds form between:", "Metal and nonmetal", "Two nonmetals", "Two metals", "Two noble gases", "A",
       "Metals lose electrons (cations) and nonmetals gain electrons (anions) → ionic bond.", "ionic bonding", 2),
    _q("Covalent bonds involve:", "Sharing electrons", "Transferring electrons", "Proton exchange", "Metallic lattices", "A",
       "Covalent bonds form when atoms share electron pairs.", "covalent bonding", 1),
    _q("How many covalent bonds does carbon typically form?", "4", "2", "3", "1", "A",
       "Carbon has 4 valence electrons and forms 4 bonds to achieve an octet.", "covalent bonding", 2),
    _q("VSEPR theory predicts:", "Molecular geometry based on electron repulsion",
       "Bond energies", "Ionic radii", "Reaction rates", "A",
       "Valence Shell Electron Pair Repulsion: electron pairs arrange to minimize repulsion.", "VSEPR", 4),
    _q("The geometry of H₂O is:", "Bent/V-shaped", "Linear", "Trigonal planar", "Tetrahedral", "A",
       "H₂O has 2 bonding pairs + 2 lone pairs → bent geometry (~104.5°).", "VSEPR", 4),
    _q("A polar covalent bond occurs when:", "Electronegativity difference is 0.4–1.7",
       "Electrons are shared equally", "EN difference > 1.7", "Only metals are involved", "A",
       "0.4–1.7 EN difference = polar covalent; >1.7 = ionic; <0.4 = nonpolar covalent.", "bond polarity", 4),
    _q("Which intermolecular force is strongest?", "Hydrogen bonding", "London dispersion", "Dipole-dipole", "Ion-induced dipole", "A",
       "H-bonds are strong (~5-30 kJ/mol) because H is bonded to F, O, or N.", "intermolecular forces", 4),
    _q("The Lewis structure of CO₂ shows:", "Two double bonds and no lone pairs on C",
       "One double bond", "Three single bonds", "A triple bond", "A",
       "O=C=O: each O has a double bond to C. C has no lone pairs (satisfies octet).", "Lewis structures", 4),
    _q("Metallic bonding is best described as:", "Sea of delocalized electrons around positive ions",
       "Covalent sharing", "Ionic attraction", "Van der Waals forces", "A",
       "Metal atoms release valence electrons into a 'sea' — explains conductivity and malleability.", "metallic bonding", 3),
]

CHEM_STOICHIOMETRY = [
    _q("One mole contains how many particles?", "6.022 × 10²³", "6.022 × 10²²", "1.602 × 10⁻¹⁹", "1000", "A",
       "Avogadro's number: 6.022 × 10²³ particles per mole.", "moles", 2),
    _q("The molar mass of H₂O is:", "18 g/mol", "16 g/mol", "20 g/mol", "10 g/mol", "A",
       "H: 2×1 = 2; O: 16. Total = 18 g/mol.", "molar mass", 2),
    _q("A balanced equation satisfies:", "Conservation of mass and atoms",
       "Conservation of charge only", "Conservation of volume", "Equal moles on both sides", "A",
       "Balanced equations have equal numbers of each atom on both sides (law of conservation of mass).", "balancing equations", 2),
    _q("In 2H₂ + O₂ → 2H₂O, how many moles of H₂O form from 4 mol H₂?",
       "4 mol", "2 mol", "8 mol", "1 mol", "A",
       "Mole ratio H₂:H₂O = 2:2 = 1:1. 4 mol H₂ → 4 mol H₂O.", "mole ratios", 4),
    _q("Percent yield = ?", "(actual yield / theoretical yield) × 100",
       "(theoretical / actual) × 100", "(actual + theoretical) / 100", "actual - theoretical", "A",
       "% yield = (actual/theoretical) × 100.", "percent yield", 3),
    _q("The limiting reagent in a reaction is:", "The reagent that runs out first",
       "The reagent in excess", "The reagent with highest molar mass", "The product", "A",
       "The limiting reagent determines how much product forms.", "limiting reagent", 4),
    _q("Molarity is defined as:", "moles of solute / liters of solution",
       "grams of solute / liters", "moles / grams", "liters / moles", "A",
       "M = n/V where n is moles and V is volume in liters.", "solutions", 3),
    _q("How many moles are in 44g of CO₂? (M=44g/mol)", "1.0 mol", "44 mol", "0.5 mol", "2.0 mol", "A",
       "n = mass/molar mass = 44/44 = 1.0 mol.", "molar calculations", 3),
    _q("Empirical formula represents:", "Simplest whole-number ratio of atoms",
       "Actual atoms in one molecule", "Structural arrangement", "Mass of the compound", "A",
       "Empirical formula shows the simplest ratio; molecular formula shows actual count.", "formula types", 3),
    _q("In a 0.5M NaCl solution of 2L, how many moles of NaCl?", "1.0 mol", "0.5 mol", "2.0 mol", "0.25 mol", "A",
       "n = M × V = 0.5 × 2 = 1.0 mol.", "molarity calculations", 4),
]

CHEM_AP = [
    _q("Which thermodynamic condition guarantees a spontaneous reaction?", "ΔG < 0",
       "ΔH < 0 only", "ΔS > 0 only", "ΔG > 0", "A",
       "ΔG = ΔH - TΔS. Spontaneous when ΔG < 0 (Gibbs free energy decreases).", "thermodynamics", 7),
    _q("Le Chatelier's principle states that if stress is applied to an equilibrium:", "The system shifts to relieve the stress",
       "The equilibrium constant changes", "The reaction stops", "Products increase always", "A",
       "Le Chatelier: system responds to maintain equilibrium by shifting left or right.", "equilibrium", 6),
    _q("For the reaction A ⇌ B, Keq > 1 means:", "Products are favored at equilibrium",
       "Reactants are favored", "The reaction is irreversible", "ΔG < 0 always", "A",
       "Keq > 1 means [products] > [reactants] at equilibrium.", "equilibrium constants", 6),
    _q("The Henderson-Hasselbalch equation is:", "pH = pKa + log([A⁻]/[HA])",
       "pH = pKa - log([A⁻]/[HA])", "pKa = pH + log([HA]/[A⁻])", "pH = -log[H⁺]", "A",
       "Used to calculate pH of buffer solutions.", "acid-base", 7),
    _q("Which of the following is a strong acid?", "HCl", "CH₃COOH", "H₂CO₃", "HF", "A",
       "HCl is a strong acid that completely dissociates. Acetic acid is weak.", "acids and bases", 5),
    _q("In a galvanic cell, oxidation occurs at the:", "Anode", "Cathode", "Salt bridge", "Both electrodes", "A",
       "OIL RIG: Oxidation Is Loss at the Anode; Reduction Is Gain at the Cathode.", "electrochemistry", 6),
    _q("The rate law r = k[A]² is what order with respect to A?", "Second order", "First order", "Zero order", "Third order", "A",
       "The exponent on [A] in the rate law = reaction order with respect to A.", "kinetics", 6),
    _q("Entropy (S) measures:", "The disorder or randomness of a system",
       "The heat content", "The free energy", "The enthalpy change", "A",
       "Second law: entropy of a spontaneous isolated system increases.", "thermodynamics", 5),
    _q("Which colligative property depends on number of solute particles, not type?", "Boiling point elevation",
       "Color change", "Reactivity", "Solubility", "A",
       "Colligative properties (BP elevation, FP depression, osmotic pressure) depend on particle count.", "colligative properties", 6),
    _q("A buffer resists pH change when:", "A weak acid and its conjugate base are both present",
       "A strong acid is added", "Only water is present", "pH equals 7", "A",
       "Buffer: weak acid + conjugate base pair absorbs added H⁺ or OH⁻.", "buffers", 7),
]

BIO_CELLS = [
    _q("The powerhouse of the cell is the:", "Mitochondria", "Nucleus", "Ribosome", "Chloroplast", "A",
       "Mitochondria produce ATP via cellular respiration.", "organelles", 1),
    _q("Which organelle contains the cell's DNA?", "Nucleus", "Mitochondria", "Ribosome", "Golgi apparatus", "A",
       "The nucleus houses chromosomal DNA and controls gene expression.", "organelles", 1),
    _q("Prokaryotes differ from eukaryotes in that they:", "Lack a membrane-bound nucleus",
       "Have no ribosomes", "Have larger cells", "Cannot reproduce", "A",
       "Prokaryotes (bacteria, archaea) lack a true nucleus; their DNA floats in the cytoplasm.", "cell types", 2),
    _q("What is the function of ribosomes?", "Protein synthesis", "ATP production", "DNA replication", "Cell division", "A",
       "Ribosomes translate mRNA into proteins.", "organelles", 2),
    _q("DNA replication produces:", "Two identical daughter DNA molecules",
       "One original and one new", "Four new DNA molecules", "RNA copies", "A",
       "Semi-conservative replication: each new molecule has one original + one new strand.", "DNA replication", 3),
    _q("In mitosis, how many daughter cells are produced?", "2", "4", "1", "8", "A",
       "Mitosis produces 2 genetically identical diploid daughter cells.", "cell division", 2),
    _q("Meiosis produces:", "4 haploid gametes", "2 diploid cells", "4 diploid cells", "1 haploid cell", "A",
       "Meiosis (2 divisions) produces 4 haploid cells (sperm or eggs).", "meiosis", 3),
    _q("Mendel's law of segregation states that:", "Alleles separate during gamete formation",
       "All offspring are identical", "Traits blend together", "Genes are linked", "A",
       "During meiosis, each gamete receives only one allele for each gene.", "genetics", 3),
    _q("A dominant allele:", "Masks the phenotype of the recessive allele",
       "Is always better for survival", "Is always expressed", "Is rarer in a population", "A",
       "Dominant alleles (capital letters) mask recessive alleles in heterozygotes.", "genetics", 2),
    _q("If both parents are Aa, what fraction of offspring will be aa?", "1/4", "1/2", "3/4", "0", "A",
       "Punnett square: Aa × Aa → AA:Aa:aa = 1:2:1. P(aa) = 1/4.", "Punnett squares", 3),
    _q("Which molecule carries genetic information from DNA to ribosomes?", "mRNA", "tRNA", "rRNA", "snRNA", "A",
       "Messenger RNA (mRNA) is transcribed from DNA and carries the genetic code.", "central dogma", 3),
    _q("The process of transcription converts:", "DNA to RNA", "RNA to protein", "DNA to protein", "Protein to DNA", "A",
       "Transcription: DNA → mRNA (in nucleus). Translation: mRNA → protein (at ribosomes).", "central dogma", 3),
    _q("Hardy-Weinberg equilibrium requires:", "No mutation, random mating, large population, no selection, no gene flow",
       "Constant mutation rate", "Non-random mating only", "Small isolated population", "A",
       "HWE allele frequencies stay constant in a population meeting all five conditions.", "population genetics", 6),
    _q("Natural selection acts on:", "Phenotype", "Genotype directly", "DNA only", "mRNA", "A",
       "Selection acts on observable traits (phenotype), which reflects genotype + environment.", "evolution", 4),
    _q("The structure of DNA is best described as:", "Double helix with complementary base pairing",
       "Single strand with codons", "Circular like in bacteria", "Parallel strands", "A",
       "Watson and Crick: DNA is a double helix where A pairs with T and G pairs with C.", "DNA structure", 2),
]

PHYSICS_AP = [
    _q("Newton's 2nd Law states:", "F = ma", "F = mv", "F = m/a", "a = Fm", "A",
       "Net force equals mass times acceleration.", "Newton's laws", 3),
    _q("An object in free fall near Earth's surface accelerates at approximately:", "9.8 m/s²", "9.8 m/s", "9.8 m", "1 m/s²", "A",
       "g ≈ 9.8 m/s² downward near Earth's surface.", "gravity", 2),
    _q("The work done by a force is:", "W = F·d·cos θ", "W = F·d·sin θ", "W = F/d", "W = m·v²", "A",
       "Work = force × displacement × cos(angle between them).", "work and energy", 3),
    _q("Kinetic energy is:", "KE = ½mv²", "KE = mv", "KE = mgh", "KE = F·d", "A",
       "Kinetic energy depends on mass and velocity squared.", "energy", 2),
    _q("Conservation of energy states:", "Total energy in a closed system is constant",
       "Energy can be destroyed", "KE is always conserved", "PE converts to heat always", "A",
       "First law of thermodynamics: energy cannot be created or destroyed.", "energy conservation", 3),
    _q("Momentum is defined as:", "p = mv", "p = ma", "p = Ft", "p = KE/v", "A",
       "Momentum = mass × velocity. SI unit: kg·m/s.", "momentum", 3),
    _q("In a perfectly elastic collision:", "Both KE and momentum are conserved",
       "Only momentum is conserved", "Only KE is conserved", "Neither is conserved", "A",
       "Elastic: no energy lost to deformation/heat. Inelastic: only momentum conserved.", "collisions", 5),
    _q("The period of a simple pendulum depends primarily on:", "Length and g",
       "Mass only", "Initial angle (small)", "Bob material", "A",
       "T = 2π√(L/g). Period independent of mass and small amplitude.", "simple harmonic motion", 5),
    _q("Ohm's Law is:", "V = IR", "V = I/R", "V = I + R", "R = IV", "A",
       "Voltage equals current times resistance.", "circuits", 3),
    _q("The electric field points:", "Away from positive charges, toward negative",
       "Toward positive charges", "In random directions", "Only in conductors", "A",
       "By convention, E field direction is the force direction on a positive test charge.", "electric fields", 5),
    _q("Faraday's law relates:", "Changing magnetic flux to induced EMF",
       "Current to resistance", "Charge to voltage", "Force to magnetic field", "A",
       "EMF = -dΦ/dt. Changing magnetic flux induces an electromotive force.", "electromagnetism", 7),
    _q("The speed of light in a vacuum is approximately:", "3.0 × 10⁸ m/s",
       "3.0 × 10⁶ m/s", "1.5 × 10⁸ m/s", "3.0 × 10¹⁰ m/s", "A",
       "c ≈ 3.0 × 10⁸ m/s = 300,000 km/s.", "light and waves", 3),
    _q("According to special relativity, as an object approaches light speed:", "Its mass increases",
       "Its length increases", "Time speeds up", "Energy decreases", "A",
       "Relativistic mass increase: m = γm₀ where γ = 1/√(1-v²/c²).", "special relativity", 8),
    _q("The photoelectric effect: light ejects electrons only when:", "Frequency exceeds the threshold frequency",
       "Intensity is high enough", "Light is polarized", "Wavelength is long enough", "A",
       "Einstein: each photon must have E = hf ≥ work function to eject an electron.", "quantum physics", 7),
    _q("In simple harmonic motion, restoring force is:", "Proportional and opposite to displacement",
       "Constant", "Zero at equilibrium", "Proportional to velocity", "A",
       "F = -kx (Hooke's law). Restoring force always opposes displacement.", "SHM", 5),
    _q("Power is defined as:", "P = Work/time", "P = Force × time", "P = Energy × time", "P = Current/voltage", "A",
       "Power = rate of doing work = W/t, measured in Watts (J/s).", "power", 3),
    _q("Snell's law is:", "n₁sin θ₁ = n₂sin θ₂", "n₁cos θ₁ = n₂cos θ₂", "θ₁/n₁ = θ₂/n₂", "n = sin θ", "A",
       "Snell's law governs light refraction at an interface between two media.", "optics", 5),
    _q("Gauss's Law states that the electric flux through a closed surface is:", "Proportional to enclosed charge",
       "Always zero", "Equal to the electric field", "Proportional to the surface area", "A",
       "Φ = Q_enc/ε₀. Fundamental law of electrostatics.", "electrostatics", 7),
]

PHYS_MOTION = [
    _q("Average speed is defined as:", "total distance / total time", "displacement / time", "velocity × time", "acceleration × time", "A",
       "Average speed uses distance (scalar), while average velocity uses displacement (vector).", "kinematics", 2),
    _q("An object thrown horizontally follows:", "Projectile motion (parabolic path)", "Straight line", "Circular motion", "Uniform motion", "A",
       "Horizontal: constant velocity. Vertical: free fall. Combined = parabola.", "projectile motion", 3),
    _q("If velocity is constant, acceleration is:", "Zero", "9.8 m/s²", "Positive", "Undefined", "A",
       "Acceleration = Δv/t. No change in velocity → a = 0.", "kinematics", 2),
    _q("At maximum height of a projectile, vertical velocity is:", "Zero", "Maximum", "Negative", "Equal to horizontal", "A",
       "At peak, vertical component = 0 (before gravity pulls it back down).", "projectile motion", 3),
    _q("A car goes from 0 to 60 m/s in 10s. Its acceleration is:", "6 m/s²", "60 m/s²", "10 m/s²", "0.6 m/s²", "A",
       "a = Δv/t = 60/10 = 6 m/s².", "kinematics", 2),
]

# ─────────────────────────────────────────────────────────────────────────────
# ENGLISH QUESTIONS
# ─────────────────────────────────────────────────────────────────────────────

ENG_LITERARY = [
    _q("What is the theme of a story?", "The central message or insight about life",
       "The main character's name", "The plot summary", "The setting of the story", "A",
       "Theme is the underlying message the author conveys (e.g., courage, justice, identity).", "literary elements", 2),
    _q("A metaphor directly:", "Compares two unlike things without 'like' or 'as'",
       "Uses 'like' or 'as' in a comparison", "Describes the setting", "Repeats a sound", "A",
       "Metaphor: 'Life is a journey.' Simile: 'Life is like a journey.'", "figurative language", 2),
    _q("The protagonist of a story is:", "The main character", "The villain", "The narrator", "The author", "A",
       "The protagonist drives the plot and is often the hero or main focus.", "character", 1),
    _q("An unreliable narrator:", "Cannot be fully trusted due to bias or limited perspective",
       "Tells the story in third person", "Only appears once", "Has perfect knowledge", "A",
       "Unreliable narrators distort or withhold information (e.g., The Tell-Tale Heart).", "narration", 5),
    _q("Dramatic irony occurs when:", "The audience knows something characters don't",
       "A character says the opposite of what they mean", "Unexpected events happen", "Characters speak differently than they act", "A",
       "Dramatic irony: reader/audience has information the character lacks.", "irony", 4),
    _q("Alliteration is:", "Repetition of initial consonant sounds", "Repetition of vowel sounds",
       "Repetition of a word or phrase", "Comparing using 'like'", "A",
       "Example: 'Peter Piper picked a peck.' Repeated 'P' sound.", "sound devices", 2),
    _q("In media res means a narrative:", "Begins in the middle of the action", "Starts at the beginning",
       "Ends abruptly", "Uses flashbacks throughout", "A",
       "Latin: 'into the middle of things.' Stories often open at a pivotal moment.", "narrative structure", 4),
    _q("Foreshadowing is:", "Hints at future events in the story",
       "A flashback to the past", "An extended metaphor", "The story's climax", "A",
       "Foreshadowing creates suspense by planting clues about what's coming.", "narrative techniques", 3),
    _q("The climax of a story is:", "The point of highest tension or turning point",
       "The introduction of characters", "The resolution of conflict", "The exposition", "A",
       "The climax is the peak moment after which things change for the protagonist.", "plot structure", 2),
    _q("An archetype is:", "A universal symbol, character type, or situation found across cultures",
       "A specific character in one story", "A type of metaphor", "The author's biography", "A",
       "Archetypes: Hero, Shadow, Trickster, Mentor. Jung popularized the concept.", "archetypes", 5),
    _q("Point of view where the narrator uses 'I' is:", "First person", "Second person", "Third person limited", "Third omniscient", "A",
       "First person: narrator participates in the story ('I walked into the room').", "point of view", 2),
    _q("Which technique reveals character through what they say and do?", "Indirect characterization",
       "Direct characterization", "Flat characterization", "Foil", "A",
       "Direct: 'She was brave.' Indirect: show bravery through actions and dialogue.", "characterization", 3),
]

ENG_RHETORIC = [
    _q("Ethos in rhetoric appeals to:", "The speaker's credibility and character",
       "Emotions", "Logic and evidence", "The audience's self-interest", "A",
       "Ethos = credibility/authority. Pathos = emotion. Logos = logic.", "rhetorical appeals", 2),
    _q("Logos appeals to:", "Logic, reason, and evidence", "Emotion", "Speaker credibility", "Cultural norms", "A",
       "Logos: statistical data, logical reasoning, factual evidence.", "rhetorical appeals", 2),
    _q("Pathos appeals to:", "Emotions and feelings of the audience",
       "Facts and statistics", "Author's credentials", "Cultural traditions", "A",
       "Pathos: stories, vivid language, emotional examples that move the audience.", "rhetorical appeals", 2),
    _q("The rhetorical situation includes:", "Speaker, audience, purpose, context, and text",
       "Only the speaker and message", "Just the thesis and evidence", "The plot and theme", "A",
       "Rhetorical situation = SOAPS: Speaker, Occasion, Audience, Purpose, Subject.", "rhetorical situation", 3),
    _q("Anaphora is:", "Repetition of words at the beginning of successive clauses",
       "Repetition at the end of clauses", "A question posed to the audience", "An understatement", "A",
       "Example: 'We shall fight on the beaches, we shall fight on the landing grounds...' (Churchill).", "rhetorical devices", 4),
    _q("A rhetorical question is asked:", "For effect, not expecting an answer",
       "To gather data", "Only in debates", "At the end of arguments", "A",
       "Rhetorical questions engage the audience without requiring a response.", "rhetorical devices", 3),
    _q("Diction refers to:", "Word choice and vocabulary", "Sentence structure",
       "The main argument", "The conclusion", "A",
       "Diction: formal vs. informal, connotation vs. denotation, precise vs. vague.", "style", 3),
    _q("The tone of a text is best defined as:", "The author's attitude toward the subject or audience",
       "The plot of the story", "The thesis statement", "The emotional response of the reader", "A",
       "Tone is conveyed through diction, syntax, and imagery.", "tone and mood", 3),
    _q("A counter-argument in an essay is:", "An opposing view the writer then refutes",
       "The writer's main claim", "Supporting evidence", "The conclusion", "A",
       "Addressing counterarguments strengthens credibility by showing fairness.", "argumentation", 4),
    _q("Chiasmus is a rhetorical device where:", "The grammatical structure is reversed in successive clauses",
       "Words are repeated at the start", "A list of items is provided", "Emotional language builds to a peak", "A",
       "Example: 'Ask not what your country can do for you—ask what you can do for your country.'", "rhetorical devices", 6),
]

ENG_GRAMMAR = [
    _q("A comma splice is:", "Two independent clauses joined by only a comma",
       "A correctly placed comma", "Missing punctuation at sentence end", "An unnecessary comma", "A",
       "Comma splice: 'I went home, I was tired.' Fix: add conjunction or use semicolon.", "punctuation", 3),
    _q("A dangling modifier occurs when:", "The modifier doesn't clearly refer to the right subject",
       "Too many adjectives are used", "Adverbs modify wrong words", "Passive voice is used", "A",
       "Example: 'Running down the street, my hat blew off.' (Who was running?)", "syntax", 4),
    _q("A parallel structure requires:", "Similar grammatical forms in a series",
       "Identical words repeated", "Varying sentence length", "Consistent verb tense only", "A",
       "'I like hiking, swimming, and to run.' → 'hiking, swimming, and running' (parallel).", "parallel structure", 4),
    _q("The subjunctive mood is used to express:", "Wishes, hypotheticals, and contrary-to-fact statements",
       "Commands", "Past events", "Future certainty", "A",
       "Example: 'If I were president...' (not 'was') — subjunctive mood.", "verb moods", 5),
    _q("Which sentence uses the active voice?", "The dog chased the cat.", "The cat was chased by the dog.",
       "The cat had been chased.", "By the dog was the cat chased.", "A",
       "Active voice: subject performs the action. Passive: subject receives it.", "voice", 3),
    _q("A semicolon is correctly used to:", "Join two independent clauses without a conjunction",
       "Separate items in a simple list", "End a sentence", "Introduce a quote", "A",
       "Semicolons link closely related independent clauses: 'I love rain; it calms me.'", "punctuation", 4),
]

# ─────────────────────────────────────────────────────────────────────────────
# COMPUTER SCIENCE QUESTIONS
# ─────────────────────────────────────────────────────────────────────────────

CS_PYTHON = [
    _q("What does print('Hello') do in Python?", "Displays 'Hello' to the console",
       "Stores 'Hello' in memory", "Creates a file named Hello", "Defines a function", "A",
       "print() outputs its argument to standard output.", "Python basics", 1),
    _q("What is the correct way to assign a variable in Python?", "x = 5", "int x = 5", "x := 5", "let x = 5", "A",
       "Python uses simple assignment: variable_name = value.", "variables", 1),
    _q("What does len('Hello') return?", "5", "4", "6", "'Hello'", "A",
       "len() returns the number of characters. 'Hello' has 5 characters.", "strings", 1),
    _q("Which of these is a valid Python comment?", "# This is a comment", "// This is a comment",
       "/* comment */", "<!-- comment -->", "A",
       "Python uses # for single-line comments.", "syntax", 1),
    _q("What is the output of: print(2 ** 3)?", "8", "6", "9", "5", "A",
       "** is the exponentiation operator. 2³ = 8.", "operators", 2),
    _q("A for loop in Python iterates:", "Over a sequence (list, string, range, etc.)",
       "Only a fixed number of times", "Only while a condition is True", "Only over numbers", "A",
       "for x in sequence: → iterates over each element.", "loops", 2),
    _q("What does range(5) produce?", "0, 1, 2, 3, 4", "1, 2, 3, 4, 5", "0, 1, 2, 3, 4, 5", "5", "A",
       "range(5) generates integers from 0 to 4 (not including 5).", "range", 2),
    _q("How do you define a function in Python?", "def my_func():", "function my_func():", "func my_func():", "define my_func():", "A",
       "Python uses the 'def' keyword to define functions.", "functions", 2),
    _q("What is the output of: print(type(3.14))?", "<class 'float'>", "<class 'int'>", "<class 'str'>", "<class 'double'>", "A",
       "3.14 is a floating-point number. type() returns the data type.", "data types", 2),
    _q("A Python list is:", "An ordered, mutable collection", "An ordered, immutable collection",
       "An unordered collection of unique items", "A key-value pair collection", "A",
       "Lists are ordered and mutable. Tuples are immutable. Sets are unordered.", "data structures", 2),
    _q("How do you access the first element of a list my_list?", "my_list[0]", "my_list[1]",
       "my_list.first()", "my_list.get(0)", "A",
       "Python lists are 0-indexed. First element is at index 0.", "list indexing", 2),
    _q("What does 'append' do to a list?", "Adds an element to the end",
       "Removes the last element", "Sorts the list", "Finds an element", "A",
       "list.append(item) adds item to the end of the list.", "list methods", 2),
    _q("A dictionary in Python stores:", "Key-value pairs", "Only numbers", "Only strings", "Ordered unique elements", "A",
       "dict = {'key': value}. Access with dict['key'].", "dictionaries", 3),
    _q("What is a tuple in Python?", "An ordered, immutable sequence", "An ordered, mutable sequence",
       "An unordered collection", "A dictionary", "A",
       "Tuples use parentheses () and cannot be modified after creation.", "data structures", 3),
    _q("The 'in' keyword in Python is used to:", "Check membership in a collection",
       "Import modules", "Define a loop", "Assign variables", "A",
       "'x in my_list' returns True if x is in the list.", "membership testing", 2),
    _q("What does the 'return' statement do in a function?", "Sends a value back to the caller",
       "Prints the value", "Ends the program", "Loops back to the start", "A",
       "return ends function execution and optionally passes a value back.", "functions", 2),
    _q("What is a Python module?", "A file containing Python code that can be imported",
       "A type of loop", "A built-in function", "A comment block", "A",
       "import module_name lets you use functions from other .py files.", "modules", 3),
    _q("What will 'Hello' + ' World' produce?", "'Hello World'", "Error", "'HelloWorld'", "None", "A",
       "String concatenation: + joins strings.", "string operations", 2),
    _q("List comprehension [x**2 for x in range(4)] produces:", "[0, 1, 4, 9]",
       "[1, 4, 9, 16]", "[0, 1, 2, 3]", "[4, 9, 16, 25]", "A",
       "range(4) = 0,1,2,3. Squared: 0,1,4,9.", "list comprehensions", 4),
    _q("What is a stack data structure?", "LIFO: Last In, First Out",
       "FIFO: First In, First Out", "Random access", "Sorted order access", "A",
       "Stacks: push/pop from same end. LIFO: last added is first removed.", "data structures", 4),
]

CS_ALGORITHMS = [
    _q("The time complexity of binary search is:", "O(log n)", "O(n)", "O(n²)", "O(1)", "A",
       "Binary search halves the search space each step → O(log n).", "search algorithms", 4),
    _q("Bubble sort has a worst-case time complexity of:", "O(n²)", "O(n log n)", "O(n)", "O(log n)", "A",
       "Bubble sort makes n passes, each up to n comparisons → O(n²).", "sorting algorithms", 4),
    _q("Which sorting algorithm is generally most efficient for large datasets?", "Merge sort or Quick sort",
       "Bubble sort", "Selection sort", "Insertion sort", "A",
       "Merge sort and Quick sort: O(n log n) average. Bubble/selection/insertion: O(n²).", "sorting algorithms", 5),
    _q("A recursive function must have:", "A base case to stop recursion",
       "At least 3 recursive calls", "A loop inside", "No parameters", "A",
       "Without a base case, recursion continues infinitely and causes a stack overflow.", "recursion", 4),
    _q("What is O(1) time complexity?", "Constant time — independent of input size",
       "Linear time", "Quadratic time", "Logarithmic time", "A",
       "O(1): operations take the same time regardless of n (e.g., array index access).", "big O notation", 3),
    _q("A queue is a:", "FIFO data structure", "LIFO data structure", "Sorted structure", "Tree structure", "A",
       "Queues: enqueue at back, dequeue from front. First in, first out.", "data structures", 3),
    _q("A binary tree node has at most:", "2 children", "3 children", "1 child", "any number of children", "A",
       "Binary tree: each node has left and right children (0, 1, or 2).", "trees", 4),
    _q("Which algorithm finds the shortest path in a graph?", "Dijkstra's algorithm",
       "Bubble sort", "Depth-first search", "Binary search", "A",
       "Dijkstra's: greedy shortest-path algorithm for weighted graphs.", "graph algorithms", 7),
    _q("What does DFS stand for in graph traversal?", "Depth-First Search",
       "Data-First Sort", "Direct File System", "Default Function Search", "A",
       "DFS explores as far as possible along each branch before backtracking.", "graph traversal", 5),
    _q("The space complexity of a recursive Fibonacci function is:", "O(n)", "O(1)", "O(n²)", "O(log n)", "A",
       "Each call adds to the call stack up to n levels deep → O(n) space.", "recursion", 6),
]

CS_SQL = [
    _q("What does SELECT * FROM students do?", "Retrieves all columns and rows from students",
       "Deletes all students", "Updates all students", "Creates a table", "A",
       "SELECT * = all columns. FROM students = from that table.", "SQL basics", 2),
    _q("The WHERE clause in SQL:", "Filters rows based on a condition",
       "Sorts results", "Groups data", "Joins tables", "A",
       "WHERE filters: SELECT * FROM students WHERE grade = 'A'.", "SQL filtering", 2),
    _q("What does ORDER BY do in SQL?", "Sorts results", "Filters rows", "Groups data", "Joins tables", "A",
       "ORDER BY col ASC/DESC sorts the result set.", "SQL sorting", 2),
    _q("An SQL PRIMARY KEY:", "Uniquely identifies each row and cannot be NULL",
       "Can be duplicated", "Links two tables", "Is always a number", "A",
       "Primary key enforces entity integrity — unique, not null identifier.", "database design", 3),
    _q("A JOIN in SQL:", "Combines rows from two or more tables based on a related column",
       "Deletes data from tables", "Creates a new table", "Updates two tables", "A",
       "JOIN operations link tables by matching column values.", "SQL joins", 4),
    _q("What does COUNT(*) do?", "Counts the number of rows", "Sums a column", "Finds the max", "Averages values", "A",
       "COUNT(*) returns the total number of rows in the result set.", "aggregate functions", 3),
    _q("GROUP BY in SQL:", "Groups rows with same values for aggregate functions",
       "Sorts the data", "Filters rows", "Joins tables", "A",
       "GROUP BY + aggregate: SELECT subject, COUNT(*) FROM topics GROUP BY subject.", "SQL grouping", 4),
    _q("A FOREIGN KEY:", "References the primary key of another table",
       "Is the main identifier", "Cannot be null", "Must be unique", "A",
       "Foreign keys enforce referential integrity between tables.", "database design", 4),
]

# ─────────────────────────────────────────────────────────────────────────────
# AP CHEMISTRY (AP Level)
# ─────────────────────────────────────────────────────────────────────────────

AP_CHEM_THERMO = [
    _q("ΔG = ΔH - TΔS. When is a reaction always spontaneous?", "ΔH < 0 and ΔS > 0",
       "ΔH > 0 and ΔS > 0", "ΔH < 0 and ΔS < 0", "ΔH > 0 and ΔS < 0", "A",
       "ΔH negative (exothermic) and ΔS positive (increasing disorder) → ΔG < 0 always.", "thermodynamics", 7),
    _q("The standard enthalpy of formation of an element in its standard state is:", "Zero",
       "Positive", "Negative", "Unknown", "A",
       "By definition, ΔHf° of elements in standard state = 0 kJ/mol.", "enthalpy", 6),
    _q("Hess's Law states:", "ΔH of a reaction is the sum of ΔH of individual steps",
       "ΔH depends on the path taken", "Enthalpy equals entropy", "ΔH = TΔS always", "A",
       "Hess's Law: enthalpy is a state function, path-independent.", "Hess's law", 7),
    _q("A negative ΔS for a reaction is most likely when:", "Gas molecules decrease (e.g., 2 mol → 1 mol gas)",
       "Temperature increases", "A liquid becomes a gas", "A solid dissolves", "A",
       "Fewer gas moles = less disorder = negative ΔS.", "entropy", 7),
    _q("The equilibrium constant K relates to ΔG° by:", "ΔG° = -RT ln K",
       "ΔG° = RT/K", "K = ΔG°/T", "ΔG° = RT × K", "A",
       "This relationship connects thermodynamics to equilibrium: K = e^(-ΔG°/RT).", "free energy", 8),
]

AP_CHEM_KINETICS = [
    _q("The rate-determining step in a reaction mechanism is:", "The slowest step",
       "The fastest step", "The last step", "The endothermic step", "A",
       "The slowest elementary step controls overall reaction rate.", "reaction mechanisms", 7),
    _q("A reaction with rate = k[A][B]² is:", "First order in A, second order in B, third order overall",
       "Second order overall", "First order overall", "Zero order", "A",
       "Total order = sum of exponents = 1 + 2 = 3.", "rate laws", 6),
    _q("The Arrhenius equation shows that reaction rate increases with temperature because:",
       "More molecules have sufficient activation energy",
       "Activation energy decreases", "Collision frequency decreases", "Entropy decreases", "A",
       "k = Ae^(-Ea/RT). Higher T → more molecules exceed Ea.", "Arrhenius equation", 7),
    _q("A catalyst increases reaction rate by:", "Providing an alternative pathway with lower activation energy",
       "Increasing reactant concentration", "Changing ΔG of reaction", "Raising temperature", "A",
       "Catalysts lower Ea without being consumed or changing equilibrium position.", "catalysis", 6),
]

AP_PHYS_WAVES = [
    _q("Young's double-slit experiment demonstrates:", "The wave nature of light through interference",
       "The particle nature", "Light reflection", "Refraction principles", "A",
       "Constructive/destructive interference pattern proves light has wave properties.", "wave-particle duality", 7),
    _q("The de Broglie wavelength of a particle is:", "λ = h/mv",
       "λ = mc²", "λ = hf", "λ = E/c", "A",
       "de Broglie: matter has wave properties with λ = h/p = h/(mv).", "quantum mechanics", 8),
    _q("Heisenberg's Uncertainty Principle states:", "Δx·Δp ≥ ℏ/2",
       "Energy is always conserved", "Electrons orbit in fixed paths", "Light always acts as a wave", "A",
       "Position and momentum cannot both be measured precisely simultaneously.", "uncertainty principle", 9),
]

AP_CALC_BC = [
    _q("The integral test for series convergence requires the function to be:", "Positive, continuous, and decreasing",
       "Increasing", "Periodic", "Polynomial", "A",
       "If these conditions hold, Σaₙ and ∫f(x)dx converge or diverge together.", "series convergence", 9),
    _q("The radius of convergence of a power series is found using:", "Ratio test: lim|aₙ₊₁/aₙ|",
       "Root test alone", "Integral test", "Comparison test", "A",
       "R = 1/L where L = lim|aₙ₊₁/aₙ|.", "power series", 9),
    _q("Euler's formula states: e^(iπ) + 1 =", "0", "1", "2", "i", "A",
       "e^(iπ) = cos(π) + i·sin(π) = -1 + 0i. Therefore e^(iπ) + 1 = 0.", "complex numbers", 10),
    _q("Integration by parts formula is:", "∫u dv = uv - ∫v du",
       "∫u dv = u∫v du", "∫u dv = ∫u du - ∫v dv", "∫uv dx = u∫v dx", "A",
       "IBP: derived from product rule. Choose u and dv strategically.", "integration techniques", 7),
    _q("The area between two curves y=f(x) and y=g(x) from a to b is:", "∫ₐᵇ [f(x)-g(x)] dx",
       "∫ₐᵇ f(x)·g(x) dx", "[f(b)-g(b)] - [f(a)-g(a)]", "∫ₐᵇ f(x) dx + ∫ₐᵇ g(x) dx", "A",
       "Subtract the lower curve from the upper curve and integrate.", "applications of integration", 7),
    _q("For a parametric curve x=f(t), y=g(t), dy/dx =", "g'(t)/f'(t)",
       "f'(t)/g'(t)", "g(t)/f(t)", "f(t)·g'(t)", "A",
       "dy/dx = (dy/dt)/(dx/dt) = g'(t)/f'(t).", "parametric equations", 8),
    _q("The arc length of y=f(x) from a to b is:", "∫ₐᵇ √(1+[f'(x)]²) dx",
       "∫ₐᵇ f'(x) dx", "∫ₐᵇ [f(x)]² dx", "∫ₐᵇ √f(x) dx", "A",
       "Arc length formula derived from the distance element ds = √(dx²+dy²).", "arc length", 8),
]

# ─────────────────────────────────────────────────────────────────────────────
# GEOMETRY / TRIGONOMETRY  (MHS Sophomore Math)
# ─────────────────────────────────────────────────────────────────────────────

GEOM_PROOFS = [
    _q("Which of the following is a valid definition of a theorem?", "A statement proven using definitions, postulates, and other theorems",
       "An accepted fact without proof", "A conjecture based on examples", "A geometric figure", "A",
       "Postulates are accepted without proof; theorems require proof.", "proofs", 2),
    _q("In a two-column proof, the right column contains:", "Reasons (definitions, postulates, theorems)",
       "Statements only", "Diagrams", "Counterexamples", "A",
       "Left column = Statements; Right column = Reasons.", "proofs", 2),
    _q("Inductive reasoning leads to:", "A conjecture based on patterns",
       "A guaranteed conclusion", "A formal proof", "A theorem", "A",
       "Inductive: observe patterns, form conjecture. Not guaranteed to be true.", "logic", 2),
    _q("A conditional statement 'If P, then Q' — its contrapositive is:", "If not Q, then not P",
       "If Q, then P", "If not P, then not Q", "If P, then not Q", "A",
       "Contrapositive: switches and negates both parts. Logically equivalent to original.", "logic", 3),
    _q("The converse of 'If angles are supplementary, then they sum to 180°' is:",
       "If angles sum to 180°, then they are supplementary",
       "If angles are not supplementary, they don't sum to 180°",
       "If angles do not sum to 180°, they are not supplementary",
       "Supplementary angles are equal", "A",
       "Converse: switch the hypothesis and conclusion.", "logic", 3),
    _q("Which postulate states that a line contains at least two points?",
       "Line Postulate", "Segment Addition Postulate", "Angle Addition Postulate", "Ruler Postulate", "A",
       "Basic geometry postulate: a line is defined by at least two distinct points.", "postulates", 2),
    _q("The Segment Addition Postulate states that if B is between A and C, then:",
       "AB + BC = AC", "AB = BC", "AC + BC = AB", "AB − BC = AC", "A",
       "If B is between A and C on segment AC, then AB + BC = AC.", "postulates", 2),
    _q("Vertical angles are:", "Congruent", "Supplementary", "Complementary", "Adjacent", "A",
       "Vertical angles are formed by two intersecting lines and are always congruent.", "angle relationships", 2),
    _q("Two angles that sum to 90° are called:", "Complementary", "Supplementary", "Vertical", "Linear pair", "A",
       "Complementary = 90°. Supplementary = 180°.", "angle relationships", 1),
    _q("Linear pairs are always:", "Supplementary (sum to 180°)", "Congruent", "Complementary", "Vertical", "A",
       "A linear pair consists of adjacent angles forming a straight line (180°).", "angle relationships", 2),
]

GEOM_TRIANGLES = [
    _q("SSS congruence means:", "All three sides of one triangle equal the three sides of another",
       "Two sides and the included angle are equal", "Two angles and the included side are equal", "Three angles are equal", "A",
       "Side-Side-Side: if all 3 corresponding sides are congruent, triangles are congruent.", "congruence", 2),
    _q("The sum of interior angles in any triangle is:", "180°", "360°", "90°", "270°", "A",
       "Triangle Angle Sum Theorem: the three interior angles always sum to 180°.", "triangle properties", 1),
    _q("An exterior angle of a triangle equals:", "The sum of the two non-adjacent interior angles",
       "The adjacent interior angle", "180° minus all interior angles", "90°", "A",
       "Exterior Angle Theorem: exterior angle = sum of two remote interior angles.", "triangle properties", 3),
    _q("In an isosceles triangle, the base angles are:", "Congruent", "Supplementary", "Complementary", "Obtuse", "A",
       "Isosceles Triangle Theorem: if two sides are equal, the base angles opposite them are equal.", "isosceles triangles", 2),
    _q("The hypotenuse of a right triangle is:", "The side opposite the right angle",
       "The shortest side", "Any side", "The side adjacent to the right angle", "A",
       "The hypotenuse is always opposite the 90° angle and is the longest side.", "right triangles", 1),
    _q("Triangle Inequality Theorem: the sum of any two sides must be:", "Greater than the third side",
       "Less than the third side", "Equal to the third side", "Double the third side", "A",
       "For a valid triangle: a + b > c, b + c > a, a + c > b.", "triangle inequality", 3),
    _q("Which congruence shortcut is NOT valid for triangles?", "SSA (Side-Side-Angle)",
       "SAS", "ASA", "AAS", "A",
       "SSA (or ASS) is the ambiguous case — it does NOT guarantee congruence.", "congruence", 3),
    _q("If ΔABC ≅ ΔDEF by SAS, which parts are given as congruent?",
       "Two sides and the included angle", "Three sides", "Two angles and a side", "One side only", "A",
       "SAS: Side-Angle-Side — two sides AND the angle between them.", "congruence", 3),
    _q("The midsegment of a triangle connects midpoints of two sides and is:",
       "Parallel to the third side and half its length",
       "Perpendicular to the third side", "Equal to the third side", "The angle bisector", "A",
       "Triangle Midsegment Theorem: midsegment ∥ third side and = ½(third side).", "midsegment", 4),
    _q("A point equidistant from all three vertices of a triangle is the:", "Circumcenter",
       "Incenter", "Centroid", "Orthocenter", "A",
       "Circumcenter is the intersection of perpendicular bisectors; it's the center of the circumscribed circle.", "centers of triangles", 5),
    _q("The centroid divides each median in ratio:", "2:1 from vertex to midpoint",
       "1:1", "1:2 from vertex to midpoint", "3:1", "A",
       "Centroid: located ⅔ of the way from each vertex along each median.", "centers of triangles", 5),
    _q("In a 30-60-90 triangle with hypotenuse 10, the short leg is:", "5",
       "5√3", "10√3", "10√2", "A",
       "30-60-90 ratio: 1 : √3 : 2. Short leg = hypotenuse / 2 = 5.", "special right triangles", 3),
    _q("In a 45-45-90 triangle with legs of length 6, the hypotenuse is:", "6√2",
       "6√3", "12", "3√2", "A",
       "45-45-90 ratio: 1 : 1 : √2. Hypotenuse = 6√2.", "special right triangles", 3),
    _q("If the sides of a triangle are 3, 4, and 5, it is a:", "Right triangle",
       "Obtuse triangle", "Acute triangle", "Equilateral triangle", "A",
       "3² + 4² = 9 + 16 = 25 = 5². Satisfies Pythagorean theorem → right triangle.", "Pythagorean theorem", 2),
]

GEOM_CIRCLES = [
    _q("A central angle equals:", "The intercepted arc measure",
       "Half the intercepted arc", "Twice the intercepted arc", "90° always", "A",
       "Central angle = its intercepted arc (both measured in degrees).", "arcs and angles", 3),
    _q("An inscribed angle equals:", "Half the intercepted arc",
       "The intercepted arc", "Twice the intercepted arc", "The central angle", "A",
       "Inscribed Angle Theorem: inscribed angle = ½ × intercepted arc.", "arcs and angles", 3),
    _q("A tangent to a circle is perpendicular to the radius at the:", "Point of tangency",
       "Center", "Endpoint of a diameter", "Any point", "A",
       "By theorem, a tangent line ⊥ radius at the point where they meet.", "tangents", 3),
    _q("Two tangent segments from an external point to a circle are:", "Congruent",
       "Perpendicular", "Parallel", "Bisect each other", "A",
       "Tangent segments from the same external point are always equal in length.", "tangents", 3),
    _q("The equation of a circle with center (h,k) and radius r is:",
       "(x−h)² + (y−k)² = r²", "(x+h)² + (y+k)² = r²", "x² + y² = r", "(x−h) + (y−k) = r²", "A",
       "Standard form of a circle equation: (x−h)² + (y−k)² = r².", "circle equation", 4),
    _q("Arc length formula for a circle with radius r and central angle θ (in degrees):",
       "(θ/360) × 2πr", "θ × r", "(θ/180) × πr", "θ/2πr", "A",
       "Arc length = (central angle / 360°) × circumference = (θ/360) × 2πr.", "arc length", 4),
    _q("Area of a sector with radius r and central angle θ (degrees):",
       "(θ/360) × πr²", "θ × r²", "(θ/180) × πr²", "πr²/θ", "A",
       "Sector area = (θ/360°) × πr² (fraction of the whole circle area).", "sector area", 4),
    _q("Chords that are equidistant from the center of a circle are:", "Congruent",
       "Perpendicular", "Parallel", "Tangent to each other", "A",
       "Equal distances from center → equal chord lengths (and vice versa).", "chords", 4),
    _q("An angle formed by two secants from an external point equals:",
       "Half the difference of the intercepted arcs",
       "Half the sum of the intercepted arcs",
       "The intercepted arc", "Twice the intercepted arc", "A",
       "External angle = ½|far arc − near arc|.", "secants and chords", 5),
    _q("When two chords intersect inside a circle, the products of their segments are:",
       "Equal (chord-chord product theorem)", "Supplementary", "Congruent", "Proportional to the radii", "A",
       "Chord-Chord: (segment 1)(segment 2) = (segment 3)(segment 4).", "chord intersection", 5),
]

GEOM_SIMILARITY = [
    _q("If ΔABC ~ ΔDEF, then corresponding sides are:", "Proportional",
       "Congruent", "Parallel", "Equal in area", "A",
       "Similar triangles have congruent angles and proportional (not equal) corresponding sides.", "similar triangles", 3),
    _q("AA Similarity Theorem states:", "Two pairs of congruent angles make triangles similar",
       "Three pairs of congruent sides", "Two sides proportional and included angle congruent", "One angle congruent", "A",
       "If two angles of one triangle equal two angles of another, the triangles are similar.", "similarity", 3),
    _q("A dilation with scale factor k > 1 produces:", "An enlargement",
       "A reduction", "A congruent figure", "A rotation", "A",
       "Scale factor > 1 enlarges; 0 < k < 1 reduces; k = 1 is congruent.", "dilations", 3),
    _q("If a segment is parallel to one side of a triangle and intersects the other two sides, it divides them:",
       "Proportionally (Triangle Proportionality Theorem)",
       "Into equal halves", "Into a 2:1 ratio always", "Perpendicularly", "A",
       "Side-Splitter Theorem (Triangle Proportionality): parallel segment → proportional division.", "proportionality", 4),
    _q("The ratio of the areas of two similar figures with scale factor k is:", "k²",
       "k", "k³", "2k", "A",
       "If linear scale factor is k, area scale factor is k². Volume scale factor is k³.", "area and similarity", 5),
]

GEOM_TRANSFORMATIONS = [
    _q("A reflection over the x-axis maps point (x, y) to:", "(x, −y)",
       "(−x, y)", "(−x, −y)", "(y, x)", "A",
       "Reflecting over x-axis negates the y-coordinate.", "reflections", 2),
    _q("A translation by vector (3, −2) maps point (1, 5) to:", "(4, 3)",
       "(−2, 7)", "(3, −2)", "(1, 5)", "A",
       "(1+3, 5+(−2)) = (4, 3).", "translations", 2),
    _q("A rotation of 90° counterclockwise maps (x, y) to:", "(−y, x)",
       "(y, −x)", "(−x, −y)", "(x, −y)", "A",
       "90° CCW rotation: (x, y) → (−y, x). Remember: negate first, then swap.", "rotations", 4),
    _q("Which transformation preserves both size and shape?", "Rigid motion (isometry)",
       "Dilation", "Stretch", "Shear", "A",
       "Rigid motions (translations, reflections, rotations) are isometries — they preserve distance.", "isometries", 3),
    _q("The composition of two reflections over parallel lines is equivalent to a:", "Translation",
       "Rotation", "Dilation", "Reflection", "A",
       "Two reflections over parallel lines = a translation by twice the distance between the lines.", "composition", 5),
    _q("A figure has rotational symmetry of order 4. The smallest rotation angle is:", "90°",
       "45°", "180°", "60°", "A",
       "Order 4 symmetry: 360°/4 = 90°.", "symmetry", 3),
]

GEOM_AREA_VOLUME = [
    _q("Area of a triangle with base b and height h:", "½bh", "bh", "2bh", "b + h", "A",
       "Area of triangle = ½ × base × height.", "area", 1),
    _q("Area of a trapezoid with bases b₁, b₂ and height h:", "½(b₁ + b₂)h",
       "(b₁ + b₂)h", "b₁h", "½b₁b₂h", "A",
       "Trapezoid area = average of bases × height.", "area", 2),
    _q("Volume of a rectangular prism l × w × h:", "lwh", "2(lw+lh+wh)", "lw + wh + lh", "2lwh", "A",
       "Volume = length × width × height.", "volume", 1),
    _q("Volume of a cylinder with radius r and height h:", "πr²h", "2πrh", "πrh", "2πr²h", "A",
       "V = πr²h. The base is a circle with area πr².", "volume", 2),
    _q("Volume of a cone with radius r and height h:", "⅓πr²h", "πr²h", "½πr²h", "πrh", "A",
       "V = (1/3)πr²h — one-third the volume of the enclosing cylinder.", "volume", 3),
    _q("Volume of a sphere with radius r:", "(4/3)πr³", "πr³", "4πr²", "2πr³", "A",
       "V = (4/3)πr³. Surface area (different!) = 4πr².", "volume", 3),
    _q("Cavalieri's Principle states: two solids with the same height and equal cross-sectional areas at every level have:",
       "Equal volumes", "Equal surface areas", "The same shape", "Congruent bases", "A",
       "Cavalieri's Principle allows volume comparison regardless of shape differences.", "volume", 5),
    _q("The lateral surface area of a cylinder with radius r and height h is:", "2πrh",
       "πr²h", "2πr²", "πrh", "A",
       "LSA of cylinder = circumference × height = 2πr × h.", "surface area", 3),
    _q("Doubling the radius of a sphere changes its volume by a factor of:", "8",
       "2", "4", "6", "A",
       "Volume ∝ r³. If r doubles → 2³ = 8 times the volume.", "scaling", 5),
]

# ─────────────────────────────────────────────────────────────────────────────
# US HISTORY I  (MHS Sophomore Social Studies)
# ─────────────────────────────────────────────────────────────────────────────

US_HIST_COLONIAL = [
    _q("The Mayflower Compact (1620) was significant because:", "It established self-government by consent of the governed",
       "It declared independence from Britain", "It created the first colonial legislature", "It ended religious persecution", "A",
       "The Mayflower Compact was an early model of self-governance — colonists agreed to make fair laws.", "colonial period", 2),
    _q("Which colony was established as a haven for Catholics?", "Maryland",
       "Virginia", "Massachusetts", "Pennsylvania", "A",
       "Maryland was founded by Lord Baltimore in 1632 as a refuge for English Catholics.", "colonial period", 3),
    _q("The Triangular Trade primarily involved:", "Goods, enslaved people, and raw materials between Europe, Africa, and the Americas",
       "Trade between New England and the Caribbean only", "Fur trade among Native American tribes", "Spanish trade routes to Asia", "A",
       "Triangular Trade: European manufactured goods → Africa; enslaved people → Americas; raw materials → Europe.", "colonial economy", 3),
    _q("The Great Awakening was:", "A religious revival movement in colonial America that emphasized personal faith",
       "A political movement for colonial independence", "A series of wars with Native Americans", "An economic reform effort", "A",
       "The Great Awakening (1730s–40s) strengthened individualism and challenged traditional authority — influencing Revolutionary thought.", "colonial culture", 4),
    _q("The Proclamation of 1763 angered colonists because:", "It prevented westward settlement beyond the Appalachians",
       "It imposed new taxes on tea", "It disbanded colonial militias", "It required colonists to house British soldiers", "A",
       "After the French and Indian War, Britain banned colonists from settling west of the Appalachians.", "road to revolution", 3),
    _q("'No taxation without representation' protested:", "The lack of colonial seats in the British Parliament",
       "High prices on colonial goods", "Unfair land distribution", "Slavery in the colonies", "A",
       "Colonists argued Parliament had no right to tax them since they had no representatives there.", "road to revolution", 3),
    _q("The Boston Massacre (1770) was:", "A confrontation where British soldiers killed five colonists",
       "A battle of the Revolutionary War", "The destruction of tea in Boston Harbor", "A colonial raid on British troops", "A",
       "On March 5, 1770, British soldiers fired into a crowd, killing five. Paul Revere's engraving inflamed public opinion.", "road to revolution", 3),
    _q("Which act required colonists to buy British-stamped paper for documents and newspapers?",
       "Stamp Act (1765)", "Townshend Acts", "Tea Act", "Intolerable Acts", "A",
       "The Stamp Act was the first direct internal tax on colonists, sparking widespread protest.", "road to revolution", 3),
    _q("The First Continental Congress (1774) was convened in response to:",
       "The Intolerable Acts passed after the Boston Tea Party",
       "The Battle of Lexington and Concord", "The Stamp Act", "Shays' Rebellion", "A",
       "The Intolerable Acts punished Massachusetts; delegates from 12 colonies met to coordinate a response.", "revolution", 3),
]

US_HIST_REVOLUTION = [
    _q("The Declaration of Independence was primarily authored by:", "Thomas Jefferson",
       "John Adams", "Benjamin Franklin", "George Washington", "A",
       "Jefferson drafted the Declaration in 1776; Franklin and Adams made minor edits.", "revolution", 2),
    _q("The central philosophical influence on the Declaration of Independence was:",
       "John Locke's natural rights theory (life, liberty, property)",
       "Thomas Hobbes's social contract", "Jean-Jacques Rousseau's general will", "Montesquieu's separation of powers", "A",
       "Locke argued people have natural rights and government derives power from consent of the governed.", "revolution", 4),
    _q("The Battle of Saratoga (1777) was a turning point because:",
       "It convinced France to ally with the Americans",
       "It captured the British capital", "It ended the war in the North", "Washington crossed the Delaware here", "A",
       "American victory at Saratoga proved to France that the rebels could win — France then entered the war.", "revolution", 4),
    _q("Valley Forge (1777–1778) was significant as:", "The winter encampment where the Continental Army trained and nearly collapsed",
       "A major military victory", "The location where the peace treaty was signed", "The site of the first battle", "A",
       "Valley Forge tested American resolve; Baron von Steuben drilled troops into a more effective fighting force.", "revolution", 3),
    _q("The Treaty of Paris 1783 recognized:", "American independence and set boundaries at the Mississippi River",
       "British control of Canada", "French ownership of Louisiana", "Spanish control of Florida only", "A",
       "Britain recognized US independence; boundaries set from Great Lakes south to Florida, east to Mississippi.", "revolution", 3),
    _q("The Articles of Confederation failed primarily because:", "The central government was too weak — no power to tax or enforce laws",
       "States had too little power", "The President had too much authority", "It did not allow for westward expansion", "A",
       "Under the Articles, Congress couldn't levy taxes, regulate trade, or enforce its own laws.", "constitutional period", 4),
    _q("Shays' Rebellion (1786–87) demonstrated:", "The weakness of the national government under the Articles of Confederation",
       "The strength of the Continental Army", "Popular support for the British", "The success of the Articles of Confederation", "A",
       "When Massachusetts farmers rebelled and the national government couldn't respond, it shocked leaders into calling the Constitutional Convention.", "constitutional period", 4),
]

US_HIST_CONSTITUTION = [
    _q("The Great Compromise resolved a dispute between:", "Large and small states over congressional representation",
       "North and South over slavery", "Federalists and Anti-Federalists", "East and West over land", "A",
       "Great Compromise: Senate (equal representation) + House (proportional) = bicameral Congress.", "Constitution", 3),
    _q("The Three-Fifths Compromise counted enslaved people as:", "Three-fifths of a person for taxation and representation",
       "Full persons for all purposes", "Not counted at all", "One-half for taxation only", "A",
       "Each enslaved person counted as ⅗ for apportioning House seats and direct taxes.", "Constitution", 3),
    _q("Federalism divides power between:", "The national government and state governments",
       "The three branches of the federal government", "Congress and the President", "Courts and Congress", "A",
       "Federalism = dual sovereignty: national and state governments each have defined powers.", "Constitution", 3),
    _q("The Bill of Rights was added to the Constitution primarily to:", "Protect individual rights from government infringement",
       "Strengthen the executive branch", "Create a national bank", "Expand federal power", "A",
       "Anti-Federalists demanded a bill of rights before ratifying the Constitution.", "Bill of Rights", 3),
    _q("Which Supreme Court case established judicial review?", "Marbury v. Madison (1803)",
       "McCulloch v. Maryland", "Gibbons v. Ogden", "Dred Scott v. Sandford", "A",
       "Chief Justice Marshall established in Marbury v. Madison that the Supreme Court can strike down unconstitutional laws.", "judicial review", 5),
    _q("The Louisiana Purchase (1803) approximately:", "Doubled the size of the United States",
       "Tripled US territory", "Added the Pacific Coast", "Added the Southwest", "A",
       "Napoleon sold ~828,000 square miles for $15 million, roughly doubling US territory.", "early republic", 4),
    _q("Manifest Destiny was the belief that:", "The United States was destined to expand across the North American continent",
       "Democracy would spread to Europe", "God favored American democracy", "Slavery should expand westward", "A",
       "Manifest Destiny justified westward expansion as America's divine right and mission.", "expansion", 4),
]

US_HIST_CIVIL_WAR = [
    _q("The Missouri Compromise (1820) admitted Missouri as a slave state and Maine as:", "A free state",
       "A territory", "Another slave state", "A neutral state", "A",
       "Missouri (slave) + Maine (free) maintained balance; established 36°30' line.", "antebellum", 4),
    _q("The Dred Scott decision (1857) ruled that:", "Enslaved people were property, not citizens, and had no right to sue",
       "Slavery was unconstitutional", "Congress could ban slavery in territories", "Enslaved people could be freed by moving north", "A",
       "Chief Justice Taney's ruling denied citizenship to Black Americans and declared the Missouri Compromise unconstitutional.", "antebellum", 5),
    _q("The Emancipation Proclamation (1863) freed enslaved people in:", "Confederate states in rebellion",
       "All states including border states", "The entire country immediately", "Only Northern states", "A",
       "Lincoln's proclamation applied only to Confederate states — border states were exempt to keep them in the Union.", "Civil War", 4),
    _q("The Battle of Gettysburg (1863) was significant because:", "It was the bloodiest battle and turned the tide against the Confederacy",
       "It ended the war", "It was the first major battle", "The Union was defeated here", "A",
       "Lee's army was repelled at Gettysburg — the Confederacy never invaded the North successfully again.", "Civil War", 3),
    _q("Lincoln's Gettysburg Address (1863) emphasized:", "Equality, democracy, and the purpose of the war to preserve the Union",
       "Victory celebrations", "Terms for Southern surrender", "A plan for Reconstruction", "A",
       "Lincoln redefined the war as a fight for the principle that 'all men are created equal.'", "Civil War", 4),
    _q("The 13th Amendment (1865) abolished:", "Slavery throughout the United States",
       "The poll tax", "Segregation", "Denial of voting rights based on race", "A",
       "13th: abolished slavery; 14th: citizenship and equal protection; 15th: voting rights.", "Reconstruction", 3),
    _q("The Compromise of 1877 ended Reconstruction by:", "Withdrawing federal troops from the South in exchange for the presidency",
       "Granting full civil rights to freedmen", "Electing a Democratic president", "Creating the Jim Crow laws", "A",
       "Hayes got the presidency; Democrats got federal troops withdrawn, ending Reconstruction.", "Reconstruction", 5),
]

# ─────────────────────────────────────────────────────────────────────────────
# SPANISH II  (MHS Sophomore World Language)
# ─────────────────────────────────────────────────────────────────────────────

SPAN_PRETERITE = [
    _q("The preterite tense is used for:", "Completed actions at a specific time in the past",
       "Ongoing past actions or states", "Future actions", "Habitual past actions", "A",
       "Preterite = completed past. Imperfect = ongoing/habitual past.", "preterite vs imperfect", 3),
    _q("The preterite of 'hablar' (yo) is:", "hablé", "hablaba", "hablaré", "hablo", "A",
       "Regular -ar preterite yo: -é. hablé = I spoke.", "preterite conjugation", 2),
    _q("The preterite of 'ser' and 'ir' (él) is:", "fue", "era", "es", "será", "A",
       "Ser and ir share the same preterite forms: fui, fuiste, fue, fuimos, fuisteis, fueron.", "irregular preterite", 3),
    _q("'Hacer' in preterite yo form is:", "hice", "hacía", "hago", "haré", "A",
       "Hacer (yo): hice. Note: c → z before e: hice, hiciste, hizo, hicimos, hicisteis, hicieron.", "irregular preterite", 3),
    _q("Which word triggers the preterite tense?", "ayer (yesterday)",
       "siempre (always)", "todos los días (every day)", "mientras (while)", "A",
       "Preterite triggers: ayer, anoche, el lunes pasado, de repente, una vez, etc.", "preterite triggers", 2),
    _q("'Tener' in preterite yo form is:", "tuve", "tenía", "tengo", "tendré", "A",
       "Tener preterite: tuve, tuviste, tuvo, tuvimos, tuvisteis, tuvieron.", "irregular preterite", 3),
    _q("The preterite of 'leer' (él) is:", "leyó", "leió", "leó", "leía", "A",
       "Stem-change in preterite: -eer verbs change i→y in 3rd person: leyó, leyeron.", "stem-changing preterite", 4),
    _q("'Estar' preterite (nosotros) is:", "estuvimos", "estábamos", "estaremos", "estamos", "A",
       "Estar preterite: estuve, estuviste, estuvo, estuvimos, estuvisteis, estuvieron.", "irregular preterite", 3),
]

SPAN_IMPERFECT = [
    _q("The imperfect tense is used for:", "Ongoing past states, habits, and descriptions",
       "Completed specific actions", "Future plans", "Commands", "A",
       "Imperfect: was/were doing, used to do, would (habitually) do. Duration, not completion.", "preterite vs imperfect", 3),
    _q("The imperfect of 'hablar' (tú) is:", "hablabas", "hablaste", "hablarás", "hablas", "A",
       "Regular -ar imperfect: -aba, -abas, -aba, -ábamos, -abais, -aban.", "imperfect conjugation", 2),
    _q("Which verb is irregular in the imperfect?", "ir", "hablar", "comer", "vivir", "A",
       "Only three imperfect irregulars: ir (iba), ser (era), ver (veía). All others are regular.", "irregular imperfect", 3),
    _q("The imperfect of 'ser' (ellos) is:", "eran", "fueron", "son", "serán", "A",
       "Ser imperfect: era, eras, era, éramos, erais, eran.", "irregular imperfect", 3),
    _q("'Mientras' (while) typically introduces which tense?", "Imperfect (background action)",
       "Preterite (completed action)", "Future", "Subjunctive", "A",
       "Mientras signals an ongoing background action → imperfect. Example: Mientras comía, sonó el teléfono.", "preterite vs imperfect", 4),
    _q("Translate: 'When I was a child, I used to play soccer every Saturday.'",
       "Cuando era niño, jugaba al fútbol todos los sábados",
       "Cuando fui niño, jugué al fútbol todos los sábados",
       "Cuando era niño, jugué al fútbol el sábado pasado",
       "Cuando soy niño, juego al fútbol", "A",
       "'Used to' / habitual = imperfect: era, jugaba. Every Saturday = habitual → imperfect.", "imperfect usage", 4),
]

SPAN_SUBJUNCTIVE = [
    _q("The subjunctive mood expresses:", "Doubt, desire, emotion, recommendation, or uncertainty",
       "Factual statements", "Direct commands only", "Future certainty", "A",
       "WEIRDO: Wishes, Emotion, Impersonal expressions, Recommendations, Doubt/Denial, Ojalá.", "subjunctive intro", 4),
    _q("Which expression requires the subjunctive?", "Espero que (I hope that)",
       "Sé que (I know that)", "Es verdad que (It is true that)", "Creo que (I believe that - affirmative)", "A",
       "Espero que + subjunctive. Verbs of hope/wanting trigger subjunctive in dependent clause.", "subjunctive triggers", 4),
    _q("'Hablar' in present subjunctive (yo) is:", "hable", "habla", "hablo", "hablé", "A",
       "Present subjunctive for -ar verbs: opposite vowel (-e endings). hable, hables, hable, hablemos, habléis, hablen.", "subjunctive conjugation", 5),
    _q("Which sentence correctly uses the subjunctive?", "Quiero que tú vengas a la fiesta",
       "Sé que tú vienes a la fiesta", "Creo que tú vienes", "Es obvio que ella habla español", "A",
       "Querer que + subjunctive: 'I want you to come' = Quiero que tú vengas.", "subjunctive usage", 5),
    _q("'Ojalá' always requires the:", "Subjunctive", "Indicative", "Infinitive", "Preterite", "A",
       "Ojalá (hopefully/I wish) always triggers subjunctive: Ojalá que llueva.", "subjunctive triggers", 4),
]

SPAN_OBJECT_PRONOUNS = [
    _q("Direct object pronouns in Spanish replace:", "The noun that directly receives the action",
       "The noun that indirectly receives the action", "The subject", "The verb", "A",
       "DOP: lo, la, los, las. Example: Veo a Juan → Lo veo.", "direct objects", 3),
    _q("Indirect object pronouns in Spanish answer the question:", "To whom / for whom",
       "What / whom (directly)", "Where", "When", "A",
       "IOP: me, te, le, nos, os, les. Example: Le doy el libro a María.", "indirect objects", 3),
    _q("When both DOP and IOP appear together, the order is:", "IOP before DOP",
       "DOP before IOP", "Either order is correct", "They cannot appear together", "A",
       "Order: IOP + DOP: Me lo da (He gives it to me).", "double object pronouns", 4),
    _q("'Le' and 'les' become 'se' when followed by:", "A direct object pronoun (lo/la/los/las)",
       "A reflexive pronoun", "An infinitive", "A subject pronoun", "A",
       "Le lo → Se lo (to avoid two l's). Se is used when IOP precedes DOP.", "double object pronouns", 4),
    _q("Where do object pronouns go with infinitives?", "Attached to the infinitive OR before the conjugated verb",
       "Always before the conjugated verb only", "Always attached to the past participle", "After the verb only", "A",
       "With infinitives: Quiero verlo / Lo quiero ver — both are correct.", "pronoun placement", 4),
]

# ─────────────────────────────────────────────────────────────────────────────
# ENGINEERING & DESIGN  (MHS CTE Sophomore)
# ─────────────────────────────────────────────────────────────────────────────

ENG_DESIGN = [
    _q("The engineering design process typically begins with:", "Defining the problem and identifying constraints",
       "Building a prototype immediately", "Testing materials", "Writing code", "A",
       "Step 1: Define the problem, constraints, and criteria for success before designing.", "design process", 2),
    _q("Constraints in an engineering design problem are:", "Limitations such as budget, materials, time, or size",
       "Goals the design must achieve", "Test results", "Final products", "A",
       "Criteria = what the design must do; Constraints = what limits the design.", "design process", 2),
    _q("Iteration in engineering means:", "Repeatedly improving a design based on testing feedback",
       "Copying an existing design", "Building the cheapest solution", "Eliminating all prototypes", "A",
       "Iteration is central to engineering: test → analyze → redesign → test again.", "design process", 3),
    _q("CAD stands for:", "Computer-Aided Design", "Calculated Application Drawing",
       "Computer Algorithm Development", "Civil Architecture Design", "A",
       "CAD software (like AutoCAD, Fusion 360) allows engineers to create precise 2D/3D models.", "CAD", 2),
    _q("Parametric modeling means:", "Dimensions are defined by editable parameters that update the entire model",
       "Drawing freehand on a computer", "Using fixed dimensions that cannot change", "Scanning physical objects", "A",
       "Parametric: change one dimension and the model updates automatically (Fusion 360 uses this).", "CAD", 4),
    _q("Ohm's Law states:", "V = IR (Voltage = Current × Resistance)",
       "V = I + R", "I = V + R", "R = V + I", "A",
       "V (volts) = I (amperes) × R (ohms). Foundation of DC circuit analysis.", "electrical circuits", 3),
    _q("In a series circuit, the total resistance is:", "The sum of all resistances",
       "Less than the smallest resistor", "The product of all resistances", "Equal to any one resistance", "A",
       "Series: R_total = R₁ + R₂ + R₃. Current is same throughout.", "circuits", 3),
    _q("In a parallel circuit, the total resistance is:", "Less than the smallest individual resistance",
       "The sum of all resistances", "The largest resistance", "Zero", "A",
       "Parallel: 1/R_total = 1/R₁ + 1/R₂. Total R is always less than smallest branch.", "circuits", 4),
    _q("A truss structure distributes forces through:", "Triangular members that experience tension or compression",
       "Rectangular frames that bend", "Horizontal beams only", "Arches", "A",
       "Triangles are rigid shapes; trusses convert loads into axial forces (tension/compression) in members.", "structural engineering", 4),
    _q("The factor of safety in engineering is:", "The ratio of maximum load a structure can bear to the expected load",
       "The profit margin on a project", "The number of test prototypes", "The cost-to-weight ratio", "A",
       "FoS > 1 means the design can handle more than expected loads — essential for safety.", "structural engineering", 4),
    _q("3D printing (FDM) works by:", "Melting and extruding plastic filament layer by layer",
       "Carving material away from a block", "Pouring liquid into a mold", "Pressing sheets together", "A",
       "Fused Deposition Modeling: builds up layers of melted thermoplastic filament.", "prototyping", 3),
    _q("CNC machining is a:", "Subtractive manufacturing process — removes material using computer-controlled tools",
       "Additive process that builds up layers", "Manual hand-cutting process", "Injection molding process", "A",
       "CNC (Computer Numerical Control): mills, lathes, routers — subtractive vs 3D printing (additive).", "prototyping", 4),
    _q("Young's Modulus measures a material's:", "Stiffness (ratio of stress to strain)",
       "Maximum strength before breaking", "Ability to conduct electricity", "Resistance to corrosion", "A",
       "E = σ/ε (stress/strain). High E = stiff material (steel); low E = flexible (rubber).", "materials", 5),
    _q("The NSPE Code of Ethics for engineers requires that engineers hold paramount:", "Public safety, health, and welfare",
       "Client profits", "Personal reputation", "Efficiency above all else", "A",
       "First canon of engineering ethics: 'Engineers shall hold paramount the safety, health, and welfare of the public.'", "ethics", 3),
    _q("An engineer discovers a safety flaw in a product after it ships. Ethically, they should:",
       "Report it to the appropriate parties and take corrective action",
       "Stay quiet to protect the company", "Wait for complaints before acting", "Hide the flaw in documentation", "A",
       "Engineering ethics requires disclosure of safety hazards even when inconvenient.", "ethics", 4),
]

# ─────────────────────────────────────────────────────────────────────────────
# FINANCIAL LITERACY  (MHS Required 10th Grade)
# ─────────────────────────────────────────────────────────────────────────────

FIN_LIT = [
    _q("Compound interest is:", "Interest earned on both the principal and previously earned interest",
       "Interest only on the original principal", "A fixed fee charged yearly", "A penalty for late payments", "A",
       "Compound interest grows exponentially. Simple interest = P×r×t. Compound = P(1+r)^t.", "banking", 2),
    _q("The 50/30/20 budget rule allocates income to:", "50% needs, 30% wants, 20% savings",
       "50% savings, 30% needs, 20% wants", "50% wants, 30% needs, 20% taxes", "Equal thirds to each category", "A",
       "Popular budgeting guideline: needs (rent, food), wants (entertainment), savings/debt.", "budgeting", 2),
    _q("A credit score is primarily determined by:", "Payment history and credit utilization",
       "Income level", "Number of bank accounts", "Age", "A",
       "FICO score: 35% payment history, 30% credit utilization, 15% length, 10% new credit, 10% types.", "credit", 3),
    _q("APR stands for:", "Annual Percentage Rate (yearly cost of borrowing)",
       "Adjusted Payment Ratio", "Asset Profit Return", "Annual Principal Reduction", "A",
       "APR represents the true yearly cost of a loan, including interest and fees.", "credit", 3),
    _q("A Roth IRA is advantageous because:", "Contributions are after-tax, so qualified withdrawals are tax-free",
       "Contributions are tax-deductible", "There is no contribution limit", "Withdrawals are always taxed", "A",
       "Roth IRA: pay taxes now, withdraw tax-free later — great for young investors in lower tax brackets.", "investing", 4),
    _q("The stock market index S&P 500 represents:", "The 500 largest publicly traded U.S. companies",
       "The top 500 international stocks", "All U.S. stocks equally", "Government bonds only", "A",
       "S&P 500 is a benchmark index weighted by market cap of 500 large U.S. companies.", "investing", 3),
    _q("Diversification in investing means:", "Spreading investments across different assets to reduce risk",
       "Investing all money in one stock", "Only buying government bonds", "Changing investments daily", "A",
       "'Don't put all your eggs in one basket.' Diversification reduces unsystematic risk.", "investing", 3),
    _q("A deductible in an insurance policy is:", "The amount you pay out-of-pocket before insurance covers the rest",
       "The monthly premium payment", "The maximum coverage amount", "A penalty for filing claims", "A",
       "Higher deductible = lower premium (monthly cost) but more out-of-pocket when you file a claim.", "insurance", 3),
    _q("Phishing is:", "A cybercrime using fake emails/websites to steal personal financial information",
       "A legitimate form of investment", "A type of bank account", "A budgeting strategy", "A",
       "Phishing: attackers pose as trusted sources to steal passwords, credit card numbers, or SSNs.", "identity theft", 2),
    _q("Net worth is calculated as:", "Total assets minus total liabilities",
       "Total income minus total expenses", "Savings minus debt", "Annual salary minus taxes", "A",
       "Net worth = what you own (assets) - what you owe (liabilities). Goal: grow net worth over time.", "net worth", 3),
]

# ─────────────────────────────────────────────────────────────────────────────
# EARLY AMERICAN LITERATURE  (MHS Sophomore English)
# ─────────────────────────────────────────────────────────────────────────────

ENG_EARLY_AMERICAN = [
    _q("The primary rhetorical purpose of the Declaration of Independence is to:",
       "Justify American separation from Britain to a global audience",
       "Declare war on Britain", "Establish a new government", "Abolish slavery in the colonies", "A",
       "Jefferson wrote for a 'candid world' — to legitimize the Revolution through natural rights philosophy.", "Revolutionary era", 4),
    _q("In Jonathan Edwards' 'Sinners in the Hands of an Angry God,' the primary rhetorical appeal is:",
       "Pathos — vivid images of hellfire to frighten the congregation",
       "Logos — logical arguments for salvation", "Ethos — Edwards' own moral authority", "None — it is purely narrative", "A",
       "Edwards used terrifying imagery ('spider over the fire') to emotionally move his audience to conversion.", "Puritan literature", 4),
    _q("Transcendentalism, as expressed by Emerson and Thoreau, emphasized:", "Individualism, intuition, and the spiritual value of nature",
       "Strict religious doctrine", "Industrialization and progress", "Political revolution", "A",
       "Transcendentalists believed in self-reliance, the over-soul, and finding truth through nature and intuition.", "Transcendentalism", 4),
    _q("Frederick Douglass's Narrative is significant as a literary work because:", "It uses vivid firsthand testimony to humanize enslaved people and attack the institution of slavery",
       "It is entirely fictional", "It was the first American novel", "It advocated for westward expansion", "A",
       "Douglass's autobiography powerfully demonstrated literacy and humanity to counter pro-slavery arguments.", "antebellum literature", 4),
    _q("The jeremiad, common in Puritan writing, is:", "A sermon lamenting society's decline from godly ideals and urging repentance",
       "A love poem", "A travel narrative", "A political speech", "A",
       "Jeremiads (named after the prophet Jeremiah) warn of divine punishment and call communities back to virtue.", "Puritan literature", 5),
    _q("Edgar Allan Poe's 'The Tell-Tale Heart' is an example of:", "Gothic literature — featuring psychological terror, an unreliable narrator, and supernatural atmosphere",
       "Transcendentalism", "Realism", "Abolitionist writing", "A",
       "Poe pioneered the Gothic short story: dark settings, disturbed psyche, suspense, and horror.", "Romanticism", 4),
    _q("The rhetorical technique of anaphora is best illustrated in the Declaration of Independence by:",
       "Repetition of 'He has...' in the list of grievances against King George",
       "The natural rights argument in the second paragraph",
       "The closing signatures",
       "The preamble's opening sentence", "A",
       "Anaphora: deliberate repetition at the start of successive clauses ('He has refused...He has forbidden...').", "rhetoric", 5),
    _q("Nathaniel Hawthorne's use of allegory in 'Young Goodman Brown' primarily explores:",
       "The tension between Puritan faith and the reality of human sin and doubt",
       "Abolitionist themes", "Industrial America", "Transcendentalist ideals", "A",
       "Hawthorne used allegory to critique Puritan hypocrisy and examine the corrupting nature of secret sin.", "Romanticism", 5),
    _q("Walt Whitman's 'O Captain! My Captain!' uses the extended metaphor of a ship captain to represent:",
       "Abraham Lincoln", "George Washington", "The Union Army", "Democracy itself", "A",
       "Whitman wrote this elegy mourning Lincoln's assassination — the captain who steered the ship (nation) through war.", "Civil War literature", 3),
    _q("The primary purpose of an analytical thesis statement in a literary essay is to:",
       "Make a debatable, specific claim about how a text creates meaning",
       "Summarize the plot", "List literary devices used", "State the author's biography", "A",
       "A strong thesis argues HOW and WHY the text works — it goes beyond observation to interpretation.", "essay writing", 4),
]

# ─────────────────────────────────────────────────────────────────────────────
# TOPIC-TO-QUESTION BANK MAPPING
# ─────────────────────────────────────────────────────────────────────────────

TOPIC_QUESTION_BANKS: Dict[str, List[Dict]] = {
    # ── Math: Geometry/Trig (MHS Sophomore) ──────────────────────────────────
    "proofs and logical reasoning": GEOM_PROOFS,
    "lines and angles": GEOM_PROOFS + GEOM_TRIANGLES,
    "triangles and congruence": GEOM_TRIANGLES,
    "similarity and proportions": GEOM_SIMILARITY + GEOM_TRIANGLES,
    "right triangles and pythagorean theorem": GEOM_TRIANGLES + MATH_TRIG,
    "polygons and quadrilaterals": GEOM_AREA_VOLUME + GEOM_PROOFS,
    "circles": GEOM_CIRCLES,
    "area and perimeter": GEOM_AREA_VOLUME,
    "surface area and volume": GEOM_AREA_VOLUME,
    "transformations and symmetry": GEOM_TRANSFORMATIONS,
    "trigonometric ratios (right triangle)": MATH_TRIG + GEOM_TRIANGLES,
    "unit circle and trigonometric functions": MATH_TRIG,
    "law of sines and law of cosines": MATH_TRIG,
    "discrete math and combinatorics": MATH_PROB_STATS,
    # ── Math: AP Calculus ─────────────────────────────────────────────────────
    "ap calc: limits and continuity": MATH_CALCULUS,
    "ap calc: derivatives": MATH_CALCULUS,
    "ap calc: applications of derivatives": MATH_CALCULUS,
    "ap calc: integrals": MATH_CALCULUS,
    "ap calc: applications of integrals": MATH_CALCULUS + AP_CALC_BC,
    "ap calc bc: series and sequences": AP_CALC_BC,
    "ap calc bc: parametric, polar, and vectors": AP_CALC_BC,
    # Legacy math keys
    "algebra ii review": MATH_ALGEBRA2,
    "functions": MATH_ALGEBRA2,
    "polynomials": MATH_ALGEBRA2,
    "exponents and radicals": MATH_ALGEBRA2,
    "logarithms": MATH_ALGEBRA2,
    "trigonometry basics": MATH_TRIG,
    "probability and statistics": MATH_PROB_STATS,
    "limits and continuity": MATH_CALCULUS,
    "derivatives": MATH_CALCULUS,
    "integrals": MATH_CALCULUS,
    "series and sequences": AP_CALC_BC,
    # ── Chemistry (MHS Sophomore + AP) ───────────────────────────────────────
    "measurement, sig figs, and scientific notation": CHEM_STOICHIOMETRY,
    "atomic structure": CHEM_ATOMIC,
    "periodic trends": CHEM_PERIODIC,
    "chemical bonding and vsepr": CHEM_BONDING,
    "stoichiometry and mole concept": CHEM_STOICHIOMETRY,
    "states of matter and gas laws": CHEM_STOICHIOMETRY + CHEM_AP,
    "solutions, concentration, and colligative properties": CHEM_STOICHIOMETRY + CHEM_AP,
    "reaction types and net ionic equations": CHEM_STOICHIOMETRY + CHEM_BONDING,
    "acids, bases, and ph": CHEM_AP,
    "thermochemistry and calorimetry": AP_CHEM_THERMO,
    "ap chemistry: thermodynamics": AP_CHEM_THERMO,
    "ap chemistry: kinetics": AP_CHEM_KINETICS,
    "ap chemistry: equilibrium": CHEM_AP,
    "ap chemistry: electrochemistry": CHEM_AP,
    # Legacy chem keys
    "chemistry measurement and units": CHEM_STOICHIOMETRY,
    "chemical bonding": CHEM_BONDING,
    "stoichiometry": CHEM_STOICHIOMETRY,
    "ap chemistry thermodynamics": AP_CHEM_THERMO,
    "ap chemistry kinetics": AP_CHEM_KINETICS,
    "ap chemistry equilibrium": CHEM_AP,
    "ap chemistry electrochemistry": CHEM_AP,
    # ── Biology ───────────────────────────────────────────────────────────────
    "biology cells and genetics": BIO_CELLS,
    "cell biology": BIO_CELLS,
    "genetics": BIO_CELLS,
    "evolution": BIO_CELLS,
    # ── Physics ───────────────────────────────────────────────────────────────
    "intro physics motion and forces": PHYS_MOTION + PHYSICS_AP,
    "ap physics 1: mechanics": PHYSICS_AP + PHYS_MOTION,
    "ap physics 2: e&m and modern": PHYSICS_AP + AP_PHYS_WAVES,
    "ap physics c mechanics": PHYSICS_AP + MATH_CALCULUS,
    "ap physics c: mechanics": PHYSICS_AP + MATH_CALCULUS,
    "ap physics c: electricity & magnetism": PHYSICS_AP + AP_PHYS_WAVES,
    # ── English: Early American Literature (MHS Sophomore) ───────────────────
    "native american literature and contact": ENG_EARLY_AMERICAN + ENG_LITERARY,
    "colonial and puritan writing": ENG_EARLY_AMERICAN + ENG_LITERARY,
    "revolutionary era literature": ENG_EARLY_AMERICAN + ENG_RHETORIC,
    "romanticism and transcendentalism": ENG_EARLY_AMERICAN + ENG_LITERARY,
    "antebellum and abolitionist writing": ENG_EARLY_AMERICAN + ENG_LITERARY,
    "civil war and reconstruction literature": ENG_EARLY_AMERICAN + ENG_LITERARY,
    "literary analysis and close reading": ENG_LITERARY + ENG_EARLY_AMERICAN,
    "essay writing and mla documentation": ENG_RHETORIC + ENG_GRAMMAR,
    "grammar, syntax, and style": ENG_GRAMMAR,
    "ap english literature and composition": ENG_LITERARY + ENG_RHETORIC + ENG_EARLY_AMERICAN,
    "ap english language and composition": ENG_RHETORIC + ENG_GRAMMAR + ENG_EARLY_AMERICAN,
    # Legacy English keys
    "close reading": ENG_LITERARY + ENG_RHETORIC,
    "literary analysis": ENG_LITERARY,
    "rhetorical analysis": ENG_RHETORIC,
    "argument essay writing": ENG_RHETORIC + ENG_GRAMMAR,
    "grammar and syntax": ENG_GRAMMAR,
    "vocabulary roots": ENG_GRAMMAR,
    # ── US History I (MHS Sophomore Social Studies) ───────────────────────────
    "colonial america and european settlement": US_HIST_COLONIAL,
    "road to revolution": US_HIST_COLONIAL + US_HIST_REVOLUTION,
    "the american revolution": US_HIST_REVOLUTION,
    "the constitution and founding": US_HIST_CONSTITUTION,
    "early republic and jeffersonian era": US_HIST_CONSTITUTION,
    "jacksonian era and manifest destiny": US_HIST_CONSTITUTION + US_HIST_CIVIL_WAR,
    "slavery, abolitionism, and sectional crisis": US_HIST_CIVIL_WAR,
    "the civil war": US_HIST_CIVIL_WAR,
    "reconstruction and the gilded age": US_HIST_CIVIL_WAR,
    "ap united states history": US_HIST_COLONIAL + US_HIST_REVOLUTION + US_HIST_CONSTITUTION + US_HIST_CIVIL_WAR,
    "ap u.s. government and politics": US_HIST_CONSTITUTION,
    # ── Engineering & Design (MHS CTE Sophomore) ─────────────────────────────
    "engineering design process": ENG_DESIGN,
    "cad and 3d parametric modeling": ENG_DESIGN,
    "mechanical and structural engineering": ENG_DESIGN,
    "civil engineering and urban planning": ENG_DESIGN,
    "electrical circuits and ohm's law": ENG_DESIGN,
    "prototyping and makerspace": ENG_DESIGN,
    "engineering ethics and professional practice": ENG_DESIGN,
    # ── Spanish II (MHS Sophomore World Language) ─────────────────────────────
    "spanish ii: preterite tense": SPAN_PRETERITE,
    "spanish ii: imperfect tense": SPAN_IMPERFECT,
    "spanish ii: direct and indirect object pronouns": SPAN_OBJECT_PRONOUNS,
    "spanish ii: reflexive verbs and daily routine": SPAN_OBJECT_PRONOUNS + SPAN_PRETERITE,
    "spanish ii: future and conditional": SPAN_SUBJUNCTIVE + SPAN_PRETERITE,
    "spanish ii: subjunctive mood (intro)": SPAN_SUBJUNCTIVE,
    "spanish ii: reading and cultural contexts": SPAN_PRETERITE + SPAN_IMPERFECT + SPAN_SUBJUNCTIVE,
    "ap spanish language and culture": SPAN_SUBJUNCTIVE + SPAN_PRETERITE + SPAN_IMPERFECT + SPAN_OBJECT_PRONOUNS,
    "ap spanish literature and culture": SPAN_SUBJUNCTIVE + SPAN_PRETERITE + SPAN_IMPERFECT,
    # ── Financial Literacy (MHS Required 10th grade) ──────────────────────────
    "banking and budgeting": FIN_LIT,
    "credit cards and debt management": FIN_LIT,
    "investing and building net worth": FIN_LIT,
    "insurance and identity theft": FIN_LIT,
    # ── CS ────────────────────────────────────────────────────────────────────
    "python basics": CS_PYTHON,
    "loops and functions": CS_PYTHON,
    "lists and dictionaries": CS_PYTHON,
    "debugging and testing": CS_PYTHON,
    "debugging": CS_PYTHON,
    "algorithms and big o": CS_ALGORITHMS,
    "algorithms": CS_ALGORITHMS,
    "sql basics": CS_SQL,
    "object-oriented programming": CS_PYTHON + CS_ALGORITHMS,
    "advanced algorithms and data structures": CS_ALGORITHMS,
}

# Fallback question banks by subject keyword
SUBJECT_FALLBACKS = {
    "math": GEOM_TRIANGLES + GEOM_CIRCLES + MATH_TRIG + MATH_PROB_STATS,
    "geometry": GEOM_PROOFS + GEOM_TRIANGLES + GEOM_CIRCLES + GEOM_SIMILARITY + GEOM_AREA_VOLUME + GEOM_TRANSFORMATIONS,
    "chemistry": CHEM_ATOMIC + CHEM_BONDING + CHEM_STOICHIOMETRY + CHEM_AP,
    "science": CHEM_ATOMIC + CHEM_STOICHIOMETRY + PHYS_MOTION,
    "physics": PHYS_MOTION + PHYSICS_AP,
    "english": ENG_EARLY_AMERICAN + ENG_LITERARY + ENG_RHETORIC + ENG_GRAMMAR,
    "us history": US_HIST_COLONIAL + US_HIST_REVOLUTION + US_HIST_CONSTITUTION + US_HIST_CIVIL_WAR,
    "history": US_HIST_COLONIAL + US_HIST_REVOLUTION + US_HIST_CONSTITUTION + US_HIST_CIVIL_WAR,
    "engineering": ENG_DESIGN,
    "spanish": SPAN_PRETERITE + SPAN_IMPERFECT + SPAN_SUBJUNCTIVE + SPAN_OBJECT_PRONOUNS,
    "financial": FIN_LIT,
    "computer science": CS_PYTHON + CS_ALGORITHMS + CS_SQL,
    "biology": BIO_CELLS,
    "calculus": MATH_CALCULUS + AP_CALC_BC,
}


def get_questions_for_topic(topic_name: str, subject_name: str = "", count: int = 20,
                             difficulty: int = 3) -> List[Dict[str, Any]]:
    """
    Return `count` questions for the given topic, weighted toward `difficulty`.
    Falls back to subject bank, then global bank if topic not found.
    """
    key = topic_name.lower().strip()

    # Try exact match first
    bank = TOPIC_QUESTION_BANKS.get(key)

    # Try partial match
    if not bank:
        for k, v in TOPIC_QUESTION_BANKS.items():
            if k in key or key in k:
                bank = v
                break

    # Fall back to subject
    if not bank:
        subj = subject_name.lower()
        for k, v in SUBJECT_FALLBACKS.items():
            if k in subj:
                bank = v
                break

    # Ultimate fallback: everything
    if not bank:
        bank = (MATH_ALGEBRA2 + CS_PYTHON + ENG_LITERARY + CHEM_STOICHIOMETRY + BIO_CELLS)

    # Weight questions by proximity to desired difficulty
    def weight(q: Dict) -> float:
        d = q.get("difficulty_level", 3)
        dist = abs(d - difficulty)
        return max(0.1, 1.0 - dist * 0.15)

    # Generate expanded pool by repeating with shuffled choices
    pool = list(bank)
    expanded = []
    while len(expanded) < max(count * 3, 100):
        for q in pool:
            shuffled = _shuffle_choices(q)
            expanded.append(shuffled)
        if len(expanded) >= 200:
            break

    # Weighted sample
    weights = [weight(q) for q in expanded]
    total = sum(weights)
    probs = [w / total for w in weights]

    selected_indices = []
    available = list(range(len(expanded)))
    for _ in range(min(count, len(expanded))):
        if not available:
            break
        avail_probs = [probs[i] for i in available]
        t = sum(avail_probs)
        norm = [p / t for p in avail_probs]
        r = random.random()
        cumulative = 0
        chosen_pos = 0
        for j, p in enumerate(norm):
            cumulative += p
            if r <= cumulative:
                chosen_pos = j
                break
        selected_indices.append(available.pop(chosen_pos))

    return [expanded[i] for i in selected_indices]


def _shuffle_choices(q: Dict) -> Dict:
    """Randomly rotate answer choices to prevent memorization of position."""
    choices = [
        (q["option_a"], "A"),
        (q["option_b"], "B"),
        (q["option_c"], "C"),
        (q["option_d"], "D"),
    ]
    correct_text = choices[ord(q["correct_answer"]) - ord("A")][0]

    random.shuffle(choices)
    new_q = dict(q)
    new_q["option_a"] = choices[0][0]
    new_q["option_b"] = choices[1][0]
    new_q["option_c"] = choices[2][0]
    new_q["option_d"] = choices[3][0]

    # Find which position the correct answer landed
    for i, (text, _) in enumerate(choices):
        if text == correct_text:
            new_q["correct_answer"] = chr(ord("A") + i)
            break

    return new_q


def next_difficulty(current: int, score_percent: float, consecutive_passes: int) -> int:
    """Adaptive difficulty: adjust based on performance."""
    if score_percent >= 85 and consecutive_passes >= 2:
        return min(10, current + 2)
    elif score_percent >= 70:
        return min(10, current + 1)
    elif score_percent < 70:
        return max(1, current - 1)
    return current
