import spacy

# Load spaCy NLP model
nlp = spacy.load("en_core_web_sm")

# Master Skill Database
SKILLS_DB = [

    # Programming / AI
    "python", "java", "c++", "c", "sql",
    "machine learning", "deep learning", "data science",
    "tensorflow", "pytorch", "pandas", "numpy",
    "flask", "django", "opencv", "nlp",

    # Mechanical / CAD
    "autocad", "solidworks", "catia", "ansys",
    "fusion 360", "creo", "nx cad",

    # Tools / Platforms
    "excel", "power bi", "tableau", "matlab",
    "git", "github",

    # Cloud / DevOps
    "aws", "azure", "docker", "kubernetes"
]


def extract_skills(text):

    # Convert text to lowercase
    doc = nlp(text.lower())

    found_skills = set()

    for skill in SKILLS_DB:
        if skill in doc.text:
            found_skills.add(skill)

    return list(found_skills)
