import re

skills_list = [
"python","java","c++","javascript","react","nodejs",
"machine learning","deep learning","nlp",
"sql","mongodb","docker","kubernetes",
"aws","devops","html","css","bootstrap",
"data analysis","pandas","numpy"
]

def extract_skills(text):

    doc = re.findall(r"[a-z0-9+#.]+", text.lower())

    found_skills = []

    for token in doc:
        if token in skills_list:
            found_skills.append(token)

    return list(set(found_skills))