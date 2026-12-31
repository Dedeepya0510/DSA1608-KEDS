print("COURSE RECOMMENDATION SYSTEM")
print("----------------------------")
courses = {
    "Python": {
        "interest": "Programming",
        "level": "Beginner"
    },
    "Machine Learning": {
        "interest": "AI",
        "level": "Intermediate"
    },
    "Deep Learning": {
        "interest": "AI",
        "level": "Advanced"
    },
    "Web Development": {
        "interest": "Web",
        "level": "Beginner"
    },
    "Data Science": {
        "interest": "Data",
        "level": "Intermediate"
    }
}
name = input("Enter student name: ")
interest = input("Enter your interest (Programming/AI/Web/Data): ")
level = input("Enter your skill level (Beginner/Intermediate/Advanced): ")
print("\nHello", name)
print("Your Recommended Courses:")
print("-------------------------")
found = False
for course, details in courses.items():
    if (details["interest"].lower() == interest.lower()
        and details["level"].lower() == level.lower()):
        print("Recommended Course:", course)
        found = True
if not found:
    print("No exact match found.")
    print("Here are courses suitable for your interest:")
    for course, details in courses.items():
        if details["interest"].lower() == interest.lower():
            print("-", course, "(Level:", details["level"] + ")")
    if not any(details["interest"].lower() == interest.lower()
               for details in courses.values()):
        print("Please select a valid interest.")
print("\nThank you for using the system!")
