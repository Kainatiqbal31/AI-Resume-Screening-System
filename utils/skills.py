import re

SKILLS = [
    "python", "java", "c++", "c#", "javascript", "typescript", "php", "go", "kotlin", "swift",
    "react", "angular", "vue", "next.js", "node.js", "express", "django", "flask", "fastapi", "laravel",
    "html", "css", "tailwind", "bootstrap", "rest api", "graphql",
    "sql", "mysql", "postgresql", "mongodb", "redis", "firebase",
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow", "pytorch",
    "scikit-learn", "pandas", "numpy", "data analysis", "power bi", "excel",
    "docker", "kubernetes", "aws", "azure", "gcp", "devops", "ci/cd", "git", "linux",
    "selenium", "cypress", "playwright", "jest", "manual testing", "automation testing", "jira",
    "agile", "scrum", "figma", "communication", "leadership",
]
ALIASES = {"nodejs": "node.js", "nextjs": "next.js", "postgres": "postgresql",
           "sklearn": "scikit-learn", "reactjs": "react", "react.js": "react", "k8s": "kubernetes"}


def _pattern(term):
    body = re.escape(term).replace(r"\ ", r"[\s\-]+")
    return re.compile(r"(?<![a-z0-9+#])" + body + r"(?![a-z0-9+#])")


PATTERNS = {s: _pattern(s) for s in SKILLS}
ALIAS_PATTERNS = [(_pattern(a), s) for a, s in ALIASES.items()]


def extract_skills(text):
    """Return the known skills mentioned in the text, in a stable order."""
    text = (text or "").lower()
    found = {s for s, p in PATTERNS.items() if p.search(text)}
    found |= {s for p, s in ALIAS_PATTERNS if p.search(text)}
    return [s for s in SKILLS if s in found]
