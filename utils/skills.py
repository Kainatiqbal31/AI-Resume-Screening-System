import spacy

nlp = spacy.load("en_core_web_sm")

skills_list = [
"python","java","c++","javascript","react","nodejs",
"machine learning","deep learning","nlp",
"sql","mongodb","docker","kubernetes",
"aws","devops","html","css","bootstrap",
"data analysis","pandas","numpy"
]

def extract_skills(text):

    doc = nlp(text.lower())

    found_skills = []

    for token in doc:
        if token.text in skills_list:
            found_skills.append(token.text)

    return list(set(found_skills))