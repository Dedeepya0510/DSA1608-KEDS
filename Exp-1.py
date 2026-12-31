knowledge_base = {
    "Python": {
        "type": "Programming Language",
        "used_for": ["AI", "Machine Learning", "Web Development"]
    },
    "Java": {
        "type": "Programming Language",
        "used_for": ["Application Development", "Web Development"]
    },
    "SQL": {
        "type": "Database Language",
        "used_for": ["Database Management", "Data Analysis"]
    }
}
print("KNOWLEDGE REPRESENTATION SYSTEM")
print("--------------------------------")
for subject, details in knowledge_base.items():
    print("\nSubject:", subject)
    print("Type:", details["type"])
    print("Applications:", ", ".join(details["used_for"]))
search = input("\nEnter a subject to search: ")
if search in knowledge_base:
    print("\nKnowledge Found!")
    print("Subject:", search)
    print("Type:", knowledge_base[search]["type"])
    print("Used For:", ", ".join(knowledge_base[search]["used_for"]))
else:
    print("Knowledge not available in the database.")
