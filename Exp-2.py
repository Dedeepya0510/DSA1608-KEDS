knowledge_base = {}
print("KNOWLEDGE ACQUISITION SYSTEM")
print("----------------------------")
n = int(input("How many knowledge entries do you want to add? "))
for i in range(n):
    print("\nEnter Knowledge Details")
    topic = input("Enter topic: ")
    description = input("Enter description: ")
    knowledge_base[topic] = description
    print("Knowledge successfully acquired!")
print("\nSTORED KNOWLEDGE")
print("----------------")
for topic, description in knowledge_base.items():
    print("Topic:", topic)
    print("Description:", description)
search = input("\nEnter topic to retrieve knowledge: ")
if search in knowledge_base:
    print("\nKnowledge Retrieved Successfully!")
    print("Topic:", search)
    print("Description:", knowledge_base[search])
else:
    print("Knowledge not found!")
