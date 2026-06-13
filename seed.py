"""
Seed script: creates all default subjects and topics.
Run: python seed.py
"""
import os
from datetime import date, timedelta
from dotenv import load_dotenv

load_dotenv()

from app.database import SessionLocal, engine, Base
from app.models import Subject, Topic, Mastery, TopicStatus

Base.metadata.create_all(bind=engine)

SUBJECTS = [
    {
        "name": "Math",
        "description": "Algebra II, Pre-Calc, Trigonometry, Statistics, and AP Calculus",
        "weekly_hours_target": 5.0,
        "color": "#4F46E5",
        "topics": [
            # Sophomore core
            {"name": "Algebra II Review", "description": "Linear equations, quadratics, systems, inequalities", "planned_hours": 6, "difficulty_target": 4, "is_ap": False},
            {"name": "Functions", "description": "Function notation, domain/range, transformations, composition, inverses", "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Polynomials", "description": "Factoring, polynomial division, rational root theorem, graphing", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Exponents and Radicals", "description": "Laws of exponents, rational exponents, simplifying radicals", "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Logarithms", "description": "Log properties, solving exponential/log equations, natural log, applications", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Trigonometry Basics", "description": "Unit circle, trig functions, identities, law of sines/cosines, graphing", "planned_hours": 6, "difficulty_target": 5, "is_ap": False},
            {"name": "Probability and Statistics", "description": "Counting, probability rules, distributions, mean/variance, normal distribution", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            # AP Calculus AB
            {"name": "Limits and Continuity", "description": "Definition of limit, limit laws, continuity, IVT, squeeze theorem", "planned_hours": 5, "difficulty_target": 6, "is_ap": True},
            {"name": "Derivatives", "description": "Definition, power/product/quotient/chain rules, implicit diff, related rates", "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "Applications of Derivatives", "description": "Optimization, curve sketching, MVT, L'Hôpital's rule", "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
            {"name": "Integrals", "description": "Riemann sums, FTC, u-substitution, area and accumulation", "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "Applications of Integrals", "description": "Area between curves, volumes of revolution, average value", "planned_hours": 5, "difficulty_target": 7, "is_ap": True},
            # AP Calculus BC extras
            {"name": "Series and Sequences", "description": "Convergence tests, Taylor/Maclaurin series, power series, radius of convergence", "planned_hours": 8, "difficulty_target": 9, "is_ap": True},
            {"name": "Parametric and Polar Equations", "description": "Derivatives and integrals in parametric/polar form, arc length", "planned_hours": 5, "difficulty_target": 8, "is_ap": True},
        ],
    },
    {
        "name": "Science",
        "description": "Chemistry, Biology, Physics, and AP-level courses",
        "weekly_hours_target": 5.0,
        "color": "#059669",
        "topics": [
            # Sophomore honors
            {"name": "Chemistry Measurement and Units", "description": "SI units, significant figures, dimensional analysis, scientific notation", "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Atomic Structure", "description": "Protons/neutrons/electrons, Bohr model, quantum numbers, electron configuration", "planned_hours": 5, "difficulty_target": 4, "is_ap": False},
            {"name": "Periodic Trends", "description": "Atomic radius, ionization energy, electronegativity, effective nuclear charge", "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Chemical Bonding", "description": "Ionic, covalent, metallic bonds; VSEPR; Lewis structures; IMFs", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Stoichiometry", "description": "Mole concept, molar mass, balancing equations, limiting reagent, percent yield", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Biology Cells and Genetics", "description": "Cell organelles, mitosis, meiosis, Mendelian genetics, DNA replication, central dogma", "planned_hours": 6, "difficulty_target": 4, "is_ap": False},
            {"name": "Intro Physics Motion and Forces", "description": "Kinematics, Newton's laws, projectile motion, friction, circular motion", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            # AP Chemistry
            {"name": "AP Chemistry Thermodynamics", "description": "Enthalpy, entropy, Gibbs free energy, Hess's law, calorimetry, spontaneity", "planned_hours": 8, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Chemistry Kinetics", "description": "Rate laws, reaction mechanisms, Arrhenius equation, catalysis, half-life", "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Chemistry Equilibrium", "description": "Le Chatelier's principle, Keq, Kp, Ka/Kb, pH, buffers, Henderson-Hasselbalch", "planned_hours": 8, "difficulty_target": 8, "is_ap": True},
            {"name": "AP Chemistry Electrochemistry", "description": "Redox reactions, galvanic cells, Nernst equation, electrolysis, standard potentials", "planned_hours": 6, "difficulty_target": 8, "is_ap": True},
            # AP Physics 1
            {"name": "AP Physics 1: Mechanics", "description": "Kinematics, Newton's laws, energy, momentum, rotational motion, oscillations, waves", "planned_hours": 10, "difficulty_target": 7, "is_ap": True},
            # AP Physics 2
            {"name": "AP Physics 2: E&M and Modern", "description": "Electric fields, circuits, magnetism, optics, thermodynamics, quantum/nuclear physics", "planned_hours": 10, "difficulty_target": 8, "is_ap": True},
        ],
    },
    {
        "name": "English",
        "description": "Reading, writing, rhetoric, grammar, and AP Language & Literature",
        "weekly_hours_target": 4.0,
        "color": "#DC2626",
        "topics": [
            {"name": "Close Reading", "description": "Annotation strategies, identifying tone, diction, syntax, figurative language", "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Literary Analysis", "description": "Theme, character, plot structure, narrative techniques, symbolism, archetypes", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Rhetorical Analysis", "description": "SOAPS, ethos/pathos/logos, rhetorical devices (anaphora, chiasmus, etc.), analyzing speeches/essays", "planned_hours": 5, "difficulty_target": 5, "is_ap": False},
            {"name": "Argument Essay Writing", "description": "Thesis development, evidence and reasoning, counterargument, synthesis", "planned_hours": 6, "difficulty_target": 6, "is_ap": False},
            {"name": "Grammar and Syntax", "description": "Sentence structure, punctuation, comma splices, parallel structure, modifiers, voice", "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            {"name": "Vocabulary Roots", "description": "Greek/Latin roots, prefixes/suffixes, academic vocabulary, context clues", "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            # AP English Language
            {"name": "AP Language: Synthesis Essay", "description": "Reading 6-7 sources, forming an argument, incorporating evidence, citing sources", "planned_hours": 7, "difficulty_target": 7, "is_ap": True},
            {"name": "AP Language: Free Response", "description": "Rhetorical analysis essay, argument essay, timed writing practice", "planned_hours": 6, "difficulty_target": 7, "is_ap": True},
        ],
    },
    {
        "name": "Computer Science",
        "description": "Python programming, data structures, algorithms, SQL, and CS concepts",
        "weekly_hours_target": 4.0,
        "color": "#D97706",
        "topics": [
            {"name": "Python Basics", "description": "Variables, data types, operators, input/output, conditionals, basic syntax", "planned_hours": 4, "difficulty_target": 2, "is_ap": False},
            {"name": "Loops and Functions", "description": "for/while loops, defining functions, parameters, return values, scope", "planned_hours": 4, "difficulty_target": 3, "is_ap": False},
            {"name": "Lists and Dictionaries", "description": "List methods, slicing, dictionaries, tuples, sets, comprehensions, iteration", "planned_hours": 4, "difficulty_target": 3, "is_ap": False},
            {"name": "Debugging", "description": "Reading tracebacks, common errors, print debugging, using an IDE debugger", "planned_hours": 3, "difficulty_target": 3, "is_ap": False},
            {"name": "Algorithms", "description": "Big O notation, binary search, sorting algorithms, recursion, stacks/queues", "planned_hours": 6, "difficulty_target": 6, "is_ap": False},
            {"name": "SQL Basics", "description": "SELECT, WHERE, JOIN, GROUP BY, aggregate functions, primary/foreign keys", "planned_hours": 4, "difficulty_target": 4, "is_ap": False},
            # AP CS A equivalent
            {"name": "Object-Oriented Programming", "description": "Classes, objects, inheritance, polymorphism, encapsulation, interfaces", "planned_hours": 6, "difficulty_target": 6, "is_ap": True},
            {"name": "Advanced Algorithms", "description": "Dynamic programming, graph algorithms, tree traversal, hash tables, complexity analysis", "planned_hours": 8, "difficulty_target": 8, "is_ap": True},
        ],
    },
]

# Due dates — spread over the summer (roughly 10 weeks)
START = date.today() + timedelta(days=3)


def make_due_date(week: int, day: int = 4) -> date:
    return START + timedelta(weeks=week, days=day)


# Topic due date schedule (week offset, day offset)
DUE_SCHEDULE = {
    # Math
    "Algebra II Review": (1, 0), "Functions": (2, 0), "Polynomials": (3, 0),
    "Exponents and Radicals": (3, 4), "Logarithms": (4, 0), "Trigonometry Basics": (5, 0),
    "Probability and Statistics": (5, 4), "Limits and Continuity": (6, 0),
    "Derivatives": (7, 0), "Applications of Derivatives": (7, 4),
    "Integrals": (8, 0), "Applications of Integrals": (8, 4),
    "Series and Sequences": (9, 0), "Parametric and Polar Equations": (9, 4),
    # Science
    "Chemistry Measurement and Units": (1, 2), "Atomic Structure": (2, 2),
    "Periodic Trends": (3, 2), "Chemical Bonding": (4, 2), "Stoichiometry": (5, 2),
    "Biology Cells and Genetics": (6, 2), "Intro Physics Motion and Forces": (6, 5),
    "AP Chemistry Thermodynamics": (7, 2), "AP Chemistry Kinetics": (7, 5),
    "AP Chemistry Equilibrium": (8, 2), "AP Chemistry Electrochemistry": (8, 5),
    "AP Physics 1: Mechanics": (9, 2), "AP Physics 2: E&M and Modern": (9, 5),
    # English
    "Close Reading": (1, 3), "Literary Analysis": (2, 3), "Rhetorical Analysis": (3, 3),
    "Argument Essay Writing": (4, 3), "Grammar and Syntax": (4, 6),
    "Vocabulary Roots": (5, 3), "AP Language: Synthesis Essay": (7, 3),
    "AP Language: Free Response": (8, 3),
    # CS
    "Python Basics": (1, 1), "Loops and Functions": (2, 1), "Lists and Dictionaries": (3, 1),
    "Debugging": (3, 5), "Algorithms": (5, 1), "SQL Basics": (6, 1),
    "Object-Oriented Programming": (7, 1), "Advanced Algorithms": (9, 1),
}


def seed():
    db = SessionLocal()
    try:
        # Clear existing data (safe re-run)
        existing = db.query(Subject).count()
        if existing > 0:
            print(f"Database already has {existing} subjects. Skipping seed (delete manually to re-seed).")
            return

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
                due = make_due_date(*sched) if sched else None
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
                m = Mastery(topic_id=t.id, current_difficulty=1)
                db.add(m)

        db.commit()
        print("✓ Seed complete!")
        print(f"  {len(SUBJECTS)} subjects created")
        total_topics = sum(len(s["topics"]) for s in SUBJECTS)
        print(f"  {total_topics} topics created")
        ap_count = sum(1 for s in SUBJECTS for t in s["topics"] if t.get("is_ap"))
        print(f"  {ap_count} AP-level topics")
        print("\nNext steps:")
        print("  uvicorn app.main:app --reload")
        print("  → Open http://localhost:8000")

    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed()
