"""
Seed script — MHS (Union County Magnet High School) Sophomore Year Schedule.
Based on the Academic Program Guide at mhs.ucvts.org

Sophomore required courses:
  Math:        Geometry/Trigonometry
  Science:     Chemistry
  English:     Early American Literature
  Social Studies: US History I          ← new
  CTE:         Intro to Engineering & Digital Modeling
               + Civil Engineering Design (sem)
               + Electrical Engineering Concepts (sem) ← new
  World Lang:  Spanish II               ← new
  Interdisciplinary: Financial Literacy (required 10th grade)
  Visual Arts: Dance Appreciation       (required 10th grade)
  Fitness/Health: Fitness II & Health II

AP tracks preserved for upper years:
  AP Calculus AB/BC, AP Chemistry, AP Physics C (Mech + E&M),
  AP English Lit, AP English Lang, AP US History, AP Gov, AP European History,
  AP Spanish Language & Culture, AP Spanish Literature & Culture,
  AP Biology, AP Environmental Science, AP Psychology, AP Cybersecurity,
  AP Economics (Macro/Micro), AP African American Studies

Run: python seed.py
"""
import os
from datetime import date, timedelta
from dotenv import load_dotenv

load_dotenv()

from app.database import SessionLocal, engine, Base
from app.models import Subject, Topic, Mastery, TopicStatus

Base.metadata.create_all(bind=engine)

# ─────────────────────────────────────────────────────────────────────────────
# SUBJECTS & TOPICS  (ordered by weekly study priority)
# ─────────────────────────────────────────────────────────────────────────────

SUBJECTS = [

    # ── 1. MATH ───────────────────────────────────────────────────────────────
    {
        "name": "Math",
        "description": "Geometry/Trigonometry (soph) → Math Analysis → AP Calculus AB → AP Calculus BC",
        "weekly_hours_target": 5.0,
        "color": "#4F46E5",
        "topics": [
            # ── Geometry/Trigonometry (sophomore required) ──
            {"name": "Proofs and Logical Reasoning",
             "description": "Inductive/deductive reasoning, conditional statements, two-column and paragraph proofs, postulates, theorems",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Lines and Angles",
             "description": "Parallel lines, transversals, angle pairs (alternate interior, co-interior, corresponding), perpendicular lines, angle bisectors",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Triangles and Congruence",
             "description": "Triangle congruence (SSS, SAS, ASA, AAS, HL), isoceles triangles, angle sum, exterior angles, triangle inequality",
             "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Similarity and Proportions",
             "description": "Similar polygons, AA/SAS/SSS similarity, scale factor, proportional sides, mid-segment theorem, dilations",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Right Triangles and Pythagorean Theorem",
             "description": "Pythagorean theorem and converse, special right triangles (30-60-90, 45-45-90), geometric mean, altitude to hypotenuse",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Polygons and Quadrilaterals",
             "description": "Interior/exterior angle sums, parallelograms, rectangles, rhombi, squares, trapezoids, kites — properties and proofs",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Circles",
             "description": "Arc/chord/tangent/secant theorems, central and inscribed angles, arc length, sector area, equation of a circle",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Area and Perimeter",
             "description": "Area formulas for triangles, quadrilaterals, regular polygons; composite figures; effects of scaling",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Surface Area and Volume",
             "description": "Prisms, pyramids, cylinders, cones, spheres — nets, lateral/total surface area, volume, cross-sections, Cavalieri's principle",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Transformations and Symmetry",
             "description": "Translations, reflections, rotations, dilations, compositions, congruence/similarity transformations, symmetry lines and rotational symmetry",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            {"name": "Trigonometric Ratios (Right Triangle)",
             "description": "SOH-CAH-TOA, inverse trig, angle of elevation/depression, solving right triangles, applications",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Unit Circle and Trigonometric Functions",
             "description": "Radian measure, unit circle, sin/cos/tan for all quadrants, reference angles, trig graphs and periods",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Law of Sines and Law of Cosines",
             "description": "Ambiguous case (SSA), area formula (½ab sin C), solving oblique triangles, real-world applications",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Discrete Math and Combinatorics",
             "description": "Iteration, recursion, mathematical induction, counting principles, permutations, combinations",
             "planned_hours": 3, "difficulty_target": 5, "is_ap": False},
            # ── AP Calculus AB (sequenced: prerequisites → easy → hard) ──
            # Phase 0: Pre-Calc Review
            {"name": "Pre-Calc Review: Functions and Algebra",
             "description": "Domain/range, composition, inverses, piecewise functions, transformations, factoring, rational expressions. PREREQUISITE for all calculus.",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Pre-Calc Review: Exponentials, Logs, and Trig",
             "description": "Laws of logarithms, e^x, ln(x), unit circle, all 6 trig functions, radian measure, trig identities. PREREQUISITE for calculus.",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            # Phase 1: Limits (Unit 1)
            {"name": "AP Calc: Limits and Continuity",
             "description": "Limit definition, limit laws, one-sided limits, squeeze theorem, algebraic techniques (factoring/rationalizing), limits at infinity, horizontal asymptotes, IVT.",
             "planned_hours": 6, "difficulty_target": 6, "is_ap": True},
            # Phase 2: Derivative Rules (Units 2-3)
            {"name": "AP Calc: Derivative Definition and Basic Rules",
             "description": "Derivative as limit of difference quotient, differentiability vs continuity, power rule, constant/sum/difference rules, derivatives of sin/cos/e^x/ln(x).",
             "planned_hours": 5, "difficulty_target": 6, "is_ap": True},
            {"name": "AP Calc: Product, Quotient, and Chain Rules",
             "description": "Product rule (uv)' = u'v+uv', quotient rule, chain rule for composite functions, implicit differentiation, derivatives of inverse trig functions, log differentiation.",
             "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            # Phase 3: Derivative Applications (Units 4-5)
            {"name": "AP Calc: Rates of Change and Related Rates",
             "description": "Instantaneous vs average rate of change, particle motion (position/velocity/acceleration), related rates problems, linear approximation, L'Hôpital's rule.",
             "planned_hours": 5, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Calc: Curve Sketching and Optimization",
             "description": "EVT, MVT, Rolle's theorem, critical numbers, first/second derivative tests, increasing/decreasing intervals, concavity, inflection points, absolute extrema, optimization.",
             "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            # Phase 4: Integration (Unit 6)
            {"name": "AP Calc: Integration — Definition and FTC",
             "description": "Antiderivatives, indefinite integrals, basic rules, Riemann sums (left/right/midpoint/trapezoid), definite integral as area, FTC Parts 1 & 2, net change theorem.",
             "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Calc: Integration — Techniques",
             "description": "u-substitution (change of variables), integrals of trig/exponential/rational functions, integration by parts (intro), properties of definite integrals.",
             "planned_hours": 5, "difficulty_target": 8, "is_ap": True},
            # Phase 5: Integration Applications (Unit 8)
            {"name": "AP Calc: Applications of Integrals",
             "description": "Area between curves, area w.r.t. y-axis, average value of function, accumulation problems, particle motion using integrals, cross-sectional volumes.",
             "planned_hours": 6, "difficulty_target": 8, "is_ap": True},
            # Phase 6: Differential Equations (Unit 7)
            {"name": "AP Calc: Differential Equations and Slope Fields",
             "description": "Verifying DE solutions, slope fields (sketch and interpret), separable differential equations, exponential growth/decay models, logistic growth (conceptual).",
             "planned_hours": 4, "difficulty_target": 7, "is_ap": True},
            # ── AP Calculus BC extras ──
            {"name": "AP Calc BC: Series and Sequences",
             "description": "Convergence tests (integral, comparison, ratio, alternating), Taylor/Maclaurin series, power series, interval of convergence",
             "planned_hours": 8, "difficulty_target": 9, "is_ap": True},
            {"name": "AP Calc BC: Parametric, Polar, and Vectors",
             "description": "dy/dx for parametric, arc length, polar area, vector-valued functions",
             "planned_hours": 5, "difficulty_target": 8, "is_ap": True},
        ],
    },

    # ── 2. CHEMISTRY ──────────────────────────────────────────────────────────
    {
        "name": "Chemistry",
        "description": "Sophomore required: General Chemistry (rigorous) + AP Chemistry track (junior/senior)",
        "weekly_hours_target": 5.0,
        "color": "#059669",
        "topics": [
            # ── Sophomore Chemistry (required) ──
            {"name": "Measurement, Sig Figs, and Scientific Notation",
             "description": "SI units, dimensional analysis, significant figures, scientific notation, percent error, lab techniques",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Atomic Structure",
             "description": "Protons/neutrons/electrons, Bohr model, quantum numbers, electron configuration, orbital notation, isotopes",
             "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Periodic Trends",
             "description": "Atomic radius, ionization energy, electronegativity, electron affinity, Zeff, effective nuclear charge, periodic families",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Chemical Bonding and VSEPR",
             "description": "Ionic/covalent/metallic bonds, Lewis structures, VSEPR, molecular geometry, polarity, IMFs (H-bonding, LDF, dipole-dipole)",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Stoichiometry and Mole Concept",
             "description": "Molar mass, Avogadro's number, balancing equations, mole ratios, limiting reagent, percent yield, empirical/molecular formula",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "States of Matter and Gas Laws",
             "description": "Kinetic molecular theory, Boyle's/Charles'/Gay-Lussac's laws, combined gas law, ideal gas law (PV=nRT), Dalton's law",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Solutions, Concentration, and Colligative Properties",
             "description": "Molarity, dilution, solubility rules, dissolution process, boiling point elevation, freezing point depression, osmosis",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Reaction Types and Net Ionic Equations",
             "description": "Synthesis, decomposition, single/double displacement, combustion; activity series, solubility rules, net ionic equations",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Acids, Bases, and pH",
             "description": "Arrhenius/Brønsted-Lowry definitions, pH/pOH, strong vs weak acids, neutralization, titration basics",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Thermochemistry and Calorimetry",
             "description": "Exo/endothermic reactions, enthalpy, Hess's law, q = mcΔT, bomb calorimetry, heat of reaction",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            # ── AP Chemistry ──
            {"name": "AP Chemistry: Thermodynamics",
             "description": "ΔG = ΔH − TΔS, entropy, spontaneity, standard free energy, ΔG° = −RT ln K, coupled reactions",
             "planned_hours": 8, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Chemistry: Kinetics",
             "description": "Rate laws, integrated rate laws (0th/1st/2nd order), half-life, Arrhenius equation, reaction mechanisms, catalysis",
             "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Chemistry: Equilibrium",
             "description": "Le Chatelier's principle, Keq, Kp, Ka/Kb, Henderson-Hasselbalch, buffers, solubility equilibrium (Ksp)",
             "planned_hours": 8, "difficulty_target": 8, "is_ap": True},
            {"name": "AP Chemistry: Electrochemistry",
             "description": "Galvanic vs electrolytic cells, standard reduction potentials, Nernst equation, Faraday's laws, electrolysis calculations",
             "planned_hours": 6, "difficulty_target": 8, "is_ap": True},
        ],
    },

    # ── 3. ENGLISH ────────────────────────────────────────────────────────────
    {
        "name": "English",
        "description": "Early American Literature (soph required) — colonial through Reconstruction + AP English tracks",
        "weekly_hours_target": 4.0,
        "color": "#DC2626",
        "topics": [
            # ── Early American Literature (Sophomore required) ──
            {"name": "Native American Literature and Contact",
             "description": "Oral traditions, creation myths, primary sources from contact period, themes of land and identity",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            {"name": "Colonial and Puritan Writing",
             "description": "Bradford, Winthrop, Bradstreet, Edwards — sermon structure, typology, jeremiad, close reading of primary texts",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Revolutionary Era Literature",
             "description": "Paine, Jefferson, Franklin, Phillis Wheatley — rhetoric of revolution, Declaration analysis, Enlightenment influence",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Romanticism and Transcendentalism",
             "description": "Emerson, Thoreau, Poe, Hawthorne, Melville — themes of nature, individualism, the Gothic, symbolism, allegory",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Antebellum and Abolitionist Writing",
             "description": "Douglass Narrative, Stowe, Harriet Jacobs — voice, testimony, narrative structure, slavery's rhetoric",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Civil War and Reconstruction Literature",
             "description": "Lincoln's speeches, Whitman's poetry, Dickinson, regional realism — rhetoric analysis and historical context",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Literary Analysis and Close Reading",
             "description": "Thesis development, textual evidence, TPCASTT for poetry, literary devices (irony, symbol, tone, diction), annotation",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Essay Writing and MLA Documentation",
             "description": "Analytical essay structure, MLA 9th edition citations, integrating quotes, revision strategies, research paper",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Grammar, Syntax, and Style",
             "description": "Sentence structure, comma splices, dangling modifiers, parallel structure, semicolons, active vs passive voice",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            # ── AP English ──
            {"name": "AP English Literature and Composition",
             "description": "Poetry/drama/fiction analysis, free-response essays, open-ended Q3, prose passage Q2, AP exam strategies",
             "planned_hours": 8, "difficulty_target": 8, "is_ap": True},
            {"name": "AP English Language and Composition",
             "description": "Synthesis essay (6-7 sources), rhetorical analysis essay, argument essay, ethos/pathos/logos, AP exam FRQ",
             "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
        ],
    },

    # ── 4. US HISTORY I ───────────────────────────────────────────────────────
    {
        "name": "US History I",
        "description": "Required sophomore: colonial America through Industrial Growth and Gilded Age (integrated with Early American Lit)",
        "weekly_hours_target": 3.5,
        "color": "#B45309",
        "topics": [
            {"name": "Colonial America and European Settlement",
             "description": "Spanish/French/British colonization, Jamestown, Plymouth, New England/Middle/Southern colonies, Native American interactions",
             "planned_hours": 4, "difficulty_target": 3, "is_ap": False},
            {"name": "Road to Revolution",
             "description": "Taxation without representation, Stamp Act, Boston Massacre, Tea Act, committees of correspondence, first Continental Congress",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "The American Revolution",
             "description": "Declaration of Independence, key battles, Valley Forge, French alliance, Treaty of Paris 1783, loyalists and Patriots",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "The Constitution and Founding",
             "description": "Articles of Confederation failures, Constitutional Convention, federalism, separation of powers, Bill of Rights, ratification debate",
             "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Early Republic and Jeffersonian Era",
             "description": "Washington's presidency, Hamilton vs Jefferson, XYZ Affair, Louisiana Purchase, Marbury v. Madison, War of 1812",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Jacksonian Era and Manifest Destiny",
             "description": "Jacksonian democracy, Indian Removal Act/Trail of Tears, Manifest Destiny, Texas annexation, Mexican-American War",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Slavery, Abolitionism, and Sectional Crisis",
             "description": "Slavery's expansion, Missouri Compromise, Dred Scott, Underground Railroad, abolitionist movement, Bleeding Kansas",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "The Civil War",
             "description": "Causes, secession, key battles (Bull Run, Antietam, Gettysburg), Emancipation Proclamation, military strategies, Appomattox",
             "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Reconstruction and the Gilded Age",
             "description": "Reconstruction plans, 13th/14th/15th Amendments, Freedmen's Bureau, Compromise of 1877, Industrialization, immigration",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            # ── AP US History (senior elective) ──
            {"name": "AP United States History",
             "description": "Full AP USH course: DBQ, LEQ, SAQ, chronological reasoning, periodization, primary source analysis, AP exam prep",
             "planned_hours": 10, "difficulty_target": 8, "is_ap": True},
            {"name": "AP U.S. Government and Politics",
             "description": "Constitution, institutions (Congress/POTUS/SCOTUS), civil rights, political parties, public policy, AP exam FRQ",
             "planned_hours": 8, "difficulty_target": 7, "is_ap": True},
        ],
    },

    # ── 5. ENGINEERING & DESIGN (CTE) ─────────────────────────────────────────
    {
        "name": "Engineering and Design",
        "description": "Required CTE: Intro to Engineering & Digital Modeling + Civil Engineering Design + Electrical Engineering Concepts",
        "weekly_hours_target": 3.0,
        "color": "#0891B2",
        "topics": [
            {"name": "Engineering Design Process",
             "description": "Problem definition, brainstorming, prototyping, testing, iteration, engineer's notebook, design documentation",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "CAD and 3D Parametric Modeling",
             "description": "Fusion 360 basics, parametric constraints, 3D sketching, part design, assemblies, rendering — Autodesk Fusion 360 Certification prep",
             "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Mechanical and Structural Engineering",
             "description": "Forces, statics, truss analysis, materials (stress/strain/Young's modulus), safety factors, load paths",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Civil Engineering and Urban Planning",
             "description": "Mapping, zoning ordinances, truss structures, transportation design, community planning, codes and ethics",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Electrical Circuits and Ohm's Law",
             "description": "DC circuits, series/parallel, Ohm's Law, Kirchhoff's laws, semiconductors, digital logic intro, sensors and microprocessors",
             "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Prototyping and Makerspace",
             "description": "3D printing, CNC machining, laser cutting, physical prototyping, iterative design, design reviews",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Engineering Ethics and Professional Practice",
             "description": "Codes of ethics (NSPE), case studies, intellectual property, safety and human factors, professional responsibilities",
             "planned_hours": 2, "difficulty_target": 3, "is_ap": False},
        ],
    },

    # ── 6. SPANISH II ─────────────────────────────────────────────────────────
    {
        "name": "Spanish II",
        "description": "Required world language: Spanish II (soph) → Spanish III → AP Spanish Language & Culture",
        "weekly_hours_target": 3.0,
        "color": "#7C3AED",
        "topics": [
            {"name": "Spanish II: Preterite Tense",
             "description": "Regular/irregular preterite conjugations (ser/ir/hacer/tener/estar/ver/dar), trigger words, uses vs. imperfect",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Spanish II: Imperfect Tense",
             "description": "Regular/irregular imperfect (ir/ser/ver), uses — description, habitual past, interrupted actions, contrast with preterite",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Spanish II: Direct and Indirect Object Pronouns",
             "description": "DOP/IOP placement, double object pronouns, commands with pronouns, gustar-like verbs",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            {"name": "Spanish II: Reflexive Verbs and Daily Routine",
             "description": "Reflexive pronouns, daily routine vocabulary, reciprocal verbs, verbs that change meaning with reflexive",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Spanish II: Future and Conditional",
             "description": "Simple future, irregular stems (tener/poder/salir), conditional tense, probability in present/past, si clauses (intro)",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Spanish II: Subjunctive Mood (Intro)",
             "description": "Present subjunctive formation, WEIRDO categories, noun clauses, expressions of doubt/hope/wish/emotion",
             "planned_hours": 4, "difficulty_target": 5, "is_ap": False},
            {"name": "Spanish II: Reading and Cultural Contexts",
             "description": "Intermediate reading passages, Hispanic culture (UCVTS regions), interpersonal communication, presentational skills",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            # ── AP Spanish ──
            {"name": "AP Spanish Language and Culture",
             "description": "Six themes (beauty/science/families/global challenges/identity/public life), all four skills, AP exam tasks",
             "planned_hours": 10, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Spanish Literature and Culture",
             "description": "Required reading list (Spain, Latin America, US Hispanic lit), literary analysis in Spanish, AP exam essays",
             "planned_hours": 10, "difficulty_target": 8, "is_ap": True},
        ],
    },

    # ── 7. COMPUTER SCIENCE ───────────────────────────────────────────────────
    {
        "name": "Computer Science",
        "description": "Supplemental/elective — Python, algorithms, OOP (supports engineering and CTE track; intro programming in junior CTE)",
        "weekly_hours_target": 2.0,
        "color": "#D97706",
        "topics": [
            {"name": "Python Basics",
             "description": "Variables, data types, operators, input/output, conditionals, syntax, type conversion",
             "planned_hours": 4, "difficulty_target": 2, "is_ap": False},
            {"name": "Loops and Functions",
             "description": "for/while loops, range, defining functions, parameters, return values, scope, recursion intro",
             "planned_hours": 4, "difficulty_target": 3, "is_ap": False},
            {"name": "Lists and Dictionaries",
             "description": "List methods, slicing, 2D lists, dictionaries, sets, tuples, list comprehensions, iteration patterns",
             "planned_hours": 4, "difficulty_target": 3, "is_ap": False},
            {"name": "Debugging and Testing",
             "description": "Reading tracebacks, common runtime/logic errors, print debugging, assertions, test cases",
             "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Algorithms and Big O",
             "description": "Binary search, bubble/selection/insertion/merge/quick sort, time/space complexity, recursion, stacks, queues",
             "planned_hours": 6, "difficulty_target": 6, "is_ap": False},
            {"name": "SQL Basics",
             "description": "SELECT/WHERE/ORDER BY, JOINs, GROUP BY, aggregate functions, primary/foreign keys, schema design",
             "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Object-Oriented Programming",
             "description": "Classes, objects, __init__, methods, inheritance, polymorphism, encapsulation, dunder methods",
             "planned_hours": 6, "difficulty_target": 6, "is_ap": True},
            {"name": "Advanced Algorithms and Data Structures",
             "description": "Dynamic programming, graphs (BFS/DFS/Dijkstra), trees, hash tables, heaps, NP-completeness intro",
             "planned_hours": 8, "difficulty_target": 8, "is_ap": True},
        ],
    },

    # ── 8. FINANCIAL LITERACY ─────────────────────────────────────────────────
    {
        "name": "Financial Literacy",
        "description": "Required 10th grade course (NJ graduation requirement) — banking, credit, investing, insurance",
        "weekly_hours_target": 1.0,
        "color": "#16A34A",
        "topics": [
            {"name": "Banking and Budgeting",
             "description": "Checking/savings accounts, compound interest, budgeting methods (50/30/20), FDIC, bank fees",
             "planned_hours": 2, "difficulty_target": 2, "is_ap": False},
            {"name": "Credit Cards and Debt Management",
             "description": "APR, credit scores (FICO), minimum payments, good vs bad debt, debt-to-income ratio, credit reports",
             "planned_hours": 2, "difficulty_target": 3, "is_ap": False},
            {"name": "Investing and Building Net Worth",
             "description": "Stocks, bonds, mutual funds, ETFs, index funds, 401(k)/Roth IRA, compound growth, risk tolerance",
             "planned_hours": 3, "difficulty_target": 4, "is_ap": False},
            {"name": "Insurance and Identity Theft",
             "description": "Health/auto/renters insurance, deductibles/premiums/co-pays, identity theft prevention, phishing, fraud",
             "planned_hours": 2, "difficulty_target": 2, "is_ap": False},
        ],
    },

    # ── 9. PHYSICS (AP Physics C: Mechanics track) ───────────────────────────
    {
        "name": "Physics",
        "description": "AP Physics C: Mechanics — calculus-based, college-level. Required for 10th graders who took Physics sophomore year.",
        "weekly_hours_target": 6.0,
        "color": "#7C3AED",
        "topics": [
            {"name": "1 and 2D Kinematics",
             "description": "Position, velocity, acceleration vectors; kinematic equations; free fall; projectile motion; relative motion. Calculus approach: x(t), v(t)=dx/dt, a(t)=dv/dt.",
             "planned_hours": 6, "difficulty_target": 6, "is_ap": True},
            {"name": "Forces and Newton's Laws of Motion",
             "description": "Newton's 1st/2nd/3rd laws; free-body diagrams; friction (static and kinetic); normal force; tension; inclined planes; Atwood machines; connected bodies.",
             "planned_hours": 7, "difficulty_target": 6, "is_ap": True},
            {"name": "Uniform Circular Motion and Universal Gravity and Planetary Motion",
             "description": "Centripetal acceleration a=v^2/r; centripetal force; banked curves; Newton's law of gravitation; orbital mechanics; Kepler's laws; escape velocity.",
             "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            {"name": "Work and Energy",
             "description": "Work W=Fd*cos(theta); work-energy theorem; kinetic energy; gravitational PE; elastic PE; conservation of mechanical energy; power; variable force integrals.",
             "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            {"name": "Linear Momentum and Collisions",
             "description": "Impulse-momentum theorem; conservation of momentum; elastic and perfectly inelastic collisions; 2D collisions; center of mass; rocket propulsion.",
             "planned_hours": 5, "difficulty_target": 7, "is_ap": True},
            {"name": "Rotational Kinematics and Dynamics",
             "description": "Angular position/velocity/acceleration; rotational kinematic equations; torque; moment of inertia; Newton's 2nd law for rotation (tau=I*alpha); angular momentum; rolling motion.",
             "planned_hours": 7, "difficulty_target": 8, "is_ap": True},
            {"name": "Simple Harmonic Motion",
             "description": "Restoring force F=-kx; SHM equations x(t)=A*cos(omega*t+phi); period of mass-spring and pendulum; energy in SHM; damping (conceptual).",
             "planned_hours": 5, "difficulty_target": 7, "is_ap": True},
            {"name": "Mechanical Waves and Sounds",
             "description": "Wave speed v=f*lambda; transverse vs longitudinal; superposition; interference; standing waves; harmonics; Doppler effect; sound intensity.",
             "planned_hours": 5, "difficulty_target": 6, "is_ap": False},
            {"name": "Electromagnetic Radiation",
             "description": "EM spectrum; photon energy E=hf; photoelectric effect; wave-particle duality; Compton scattering; EM wave intensity.",
             "planned_hours": 4, "difficulty_target": 7, "is_ap": True},
            {"name": "Electric Forces Field",
             "description": "Coulomb's law; electric field E=kq/r^2; superposition of fields; Gauss's law; field inside/outside conductors; field of uniformly charged sphere.",
             "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            {"name": "Electric Potential Energy",
             "description": "Electric potential V=kq/r; potential energy U=qV; work in E field; equipotential surfaces; relationship E=-dV/dx; capacitors and stored energy.",
             "planned_hours": 6, "difficulty_target": 8, "is_ap": True},
            {"name": "Derived Current and DC Circuits",
             "description": "Ohm's law; series and parallel resistors; Kirchhoff's laws (KCL and KVL); power dissipation; internal resistance; RC circuits and time constants.",
             "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "Magnetism",
             "description": "Magnetic force on charges (Lorentz force); circular motion in B field; force on current-carrying wire; Faraday's law; Lenz's law; motional EMF; solenoids.",
             "planned_hours": 7, "difficulty_target": 8, "is_ap": True},
        ],
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# DUE DATE SCHEDULE  (week offset from today, day offset)
# Summer study plan: Aug 1 start of school year targeted
# ─────────────────────────────────────────────────────────────────────────────
START = date.today() + timedelta(days=3)


def make_due(week: int, day: int = 4) -> date:
    return START + timedelta(weeks=week, days=day)


DUE_SCHEDULE = {
    # Math — Geometry/Trig topics front-loaded; AP Calc later
    "Proofs and Logical Reasoning": (1, 0),
    "Lines and Angles": (1, 4),
    "Triangles and Congruence": (2, 0),
    "Similarity and Proportions": (2, 4),
    "Right Triangles and Pythagorean Theorem": (3, 0),
    "Polygons and Quadrilaterals": (3, 4),
    "Circles": (4, 0),
    "Area and Perimeter": (4, 4),
    "Surface Area and Volume": (5, 0),
    "Transformations and Symmetry": (5, 4),
    "Trigonometric Ratios (Right Triangle)": (6, 0),
    "Unit Circle and Trigonometric Functions": (6, 4),
    "Law of Sines and Law of Cosines": (7, 0),
    "Discrete Math and Combinatorics": (7, 4),
    # AP Calc AB — sequenced by phase
    "Pre-Calc Review: Functions and Algebra": (7, 0),
    "Pre-Calc Review: Exponentials, Logs, and Trig": (7, 4),
    "AP Calc: Limits and Continuity": (8, 0),
    "AP Calc: Derivative Definition and Basic Rules": (8, 4),
    "AP Calc: Product, Quotient, and Chain Rules": (9, 0),
    "AP Calc: Rates of Change and Related Rates": (9, 4),
    "AP Calc: Curve Sketching and Optimization": (10, 0),
    "AP Calc: Integration — Definition and FTC": (10, 4),
    "AP Calc: Integration — Techniques": (11, 0),
    "AP Calc: Applications of Integrals": (11, 4),
    "AP Calc: Differential Equations and Slope Fields": (12, 0),
    "AP Calc BC: Series and Sequences": (12, 4),
    "AP Calc BC: Parametric, Polar, and Vectors": (13, 0),

    # Chemistry
    "Measurement, Sig Figs, and Scientific Notation": (1, 1),
    "Atomic Structure": (2, 1),
    "Periodic Trends": (3, 1),
    "Chemical Bonding and VSEPR": (4, 1),
    "Stoichiometry and Mole Concept": (5, 1),
    "States of Matter and Gas Laws": (6, 1),
    "Solutions, Concentration, and Colligative Properties": (7, 1),
    "Reaction Types and Net Ionic Equations": (7, 5),
    "Acids, Bases, and pH": (8, 1),
    "Thermochemistry and Calorimetry": (8, 5),
    "AP Chemistry: Thermodynamics": (9, 1),
    "AP Chemistry: Kinetics": (9, 5),
    "AP Chemistry: Equilibrium": (10, 1),
    "AP Chemistry: Electrochemistry": (10, 5),

    # English
    "Native American Literature and Contact": (1, 2),
    "Colonial and Puritan Writing": (2, 2),
    "Revolutionary Era Literature": (3, 2),
    "Romanticism and Transcendentalism": (4, 2),
    "Antebellum and Abolitionist Writing": (5, 2),
    "Civil War and Reconstruction Literature": (6, 2),
    "Literary Analysis and Close Reading": (6, 5),
    "Essay Writing and MLA Documentation": (7, 2),
    "Grammar, Syntax, and Style": (7, 5),
    "AP English Literature and Composition": (9, 2),
    "AP English Language and Composition": (9, 5),

    # US History I
    "Colonial America and European Settlement": (1, 3),
    "Road to Revolution": (2, 3),
    "The American Revolution": (3, 3),
    "The Constitution and Founding": (4, 3),
    "Early Republic and Jeffersonian Era": (5, 3),
    "Jacksonian Era and Manifest Destiny": (6, 3),
    "Slavery, Abolitionism, and Sectional Crisis": (7, 3),
    "The Civil War": (8, 3),
    "Reconstruction and the Gilded Age": (8, 6),
    "AP United States History": (10, 3),
    "AP U.S. Government and Politics": (11, 3),

    # Engineering & Design
    "Engineering Design Process": (1, 5),
    "CAD and 3D Parametric Modeling": (3, 5),
    "Mechanical and Structural Engineering": (5, 5),
    "Civil Engineering and Urban Planning": (6, 6),
    "Electrical Circuits and Ohm's Law": (7, 6),
    "Prototyping and Makerspace": (8, 6),
    "Engineering Ethics and Professional Practice": (9, 6),

    # Spanish II
    "Spanish II: Preterite Tense": (2, 6),
    "Spanish II: Imperfect Tense": (3, 6),
    "Spanish II: Direct and Indirect Object Pronouns": (4, 6),
    "Spanish II: Reflexive Verbs and Daily Routine": (5, 6),
    "Spanish II: Future and Conditional": (6, 6),
    "Spanish II: Subjunctive Mood (Intro)": (7, 6),
    "Spanish II: Reading and Cultural Contexts": (8, 0),
    "AP Spanish Language and Culture": (10, 6),
    "AP Spanish Literature and Culture": (11, 6),

    # CS
    "Python Basics": (2, 5),
    "Loops and Functions": (3, 0),
    "Lists and Dictionaries": (4, 5),
    "Debugging and Testing": (5, 0),
    "Algorithms and Big O": (6, 0),
    "SQL Basics": (7, 0),
    "Object-Oriented Programming": (8, 5),
    "Advanced Algorithms and Data Structures": (10, 0),

    # Financial Literacy (required, front-load)
    "Banking and Budgeting": (1, 6),
    "Credit Cards and Debt Management": (2, 0),
    "Investing and Building Net Worth": (3, 0),
    "Insurance and Identity Theft": (4, 0),

    # Physics (AP Physics C: Mechanics sequence)
    "1 and 2D Kinematics": (2, 1),
    "Forces and Newton's Laws of Motion": (3, 1),
    "Uniform Circular Motion and Universal Gravity and Planetary Motion": (4, 1),
    "Work and Energy": (5, 1),
    "Linear Momentum and Collisions": (6, 1),
    "Rotational Kinematics and Dynamics": (7, 1),
    "Simple Harmonic Motion": (8, 1),
    "Mechanical Waves and Sounds": (9, 1),
    "Electromagnetic Radiation": (10, 1),
    "Electric Forces Field": (11, 1),
    "Electric Potential Energy": (12, 1),
    "Derived Current and DC Circuits": (13, 1),
    "Magnetism": (14, 1),
}


def seed():
    db = SessionLocal()
    try:
        existing = db.query(Subject).count()
        if existing > 0:
            print(f"Database already has {existing} subjects.")
            print("To re-seed: dropdb study_tracker && createdb study_tracker && python seed.py")
            return

        total_topics = 0
        ap_count = 0

        for subj_data in SUBJECTS:
            s = Subject(
                name=subj_data["name"],
                description=subj_data["description"],
                weekly_hours_target=subj_data["weekly_hours_target"],
                color=subj_data["color"],
            )
            db.add(s)
            db.flush()

            for t_data in subj_data["topics"]:
                sched = DUE_SCHEDULE.get(t_data["name"])
                due = make_due(*sched) if sched else None
                t = Topic(
                    subject_id=s.id,
                    name=t_data["name"],
                    description=t_data["description"],
                    planned_hours=t_data["planned_hours"],
                    difficulty_target=t_data["difficulty_target"],
                    due_date=due,
                    status=TopicStatus.not_started,
                    is_ap=t_data.get("is_ap", False),
                )
                db.add(t)
                db.flush()
                db.add(Mastery(topic_id=t.id, current_difficulty=1))
                total_topics += 1
                if t_data.get("is_ap"):
                    ap_count += 1

        db.commit()

        print("✓ Seed complete — MHS Sophomore Year Schedule")
        print(f"  {len(SUBJECTS)} subjects")
        print(f"  {total_topics} topics total ({ap_count} AP-level)")
        print()
        print("Subjects seeded:")
        for s in SUBJECTS:
            t_count = len(s["topics"])
            ap = sum(1 for t in s["topics"] if t.get("is_ap"))
            print(f"  {s['name']:26} {t_count:2} topics  ({ap} AP)")
        print()
        print("→  uvicorn app.main:app --reload")
        print("→  http://localhost:8000")

    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed()
