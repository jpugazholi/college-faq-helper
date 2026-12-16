from pathlib import Path
import re
import webbrowser


def read_faq(path):

    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


sections = read_faq("data/faq.md")


def chatbot(question):

    question = question.lower().strip()

    if any(word in question for word in ["hi", "hello", "hey"]):
        return "Hello! Welcome to College FAQ Assistant."

    if "book" in question:
        for section in sections:
            if section["title"].lower() == "important books":
                return section["text"]

    if any(word in question for word in ["website", "portal", "link"]):
        for section in sections:
            if section["title"].lower() == "college website":
                return section["text"]

    if "open website" in question or "visit website" in question:
        webbrowser.open("https://www.google.com")
        return "Opening college website."

    words = question.split()

    for section in sections:

        title_words = re.findall(r"\w+", section["title"].lower())

        if any(word in title_words for word in words if len(word) > 2):
            return section["text"]

    return "Sorry, I could not find an answer. Please try another question."


print("================================")
print("     COLLEGE FAQ ASSISTANT")
print("================================")

print("\nAvailable topics:")

for number, section in enumerate(sections, start=1):
    print(number, section["title"])

print("\nType 'exit' to close the chatbot.")

while True:

    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Chatbot: Thank you! Goodbye.")
        break

    answer = chatbot(question)

    print("\nChatbot:", answer)

    if "open website" in question.lower() or "visit website" in question.lower():
        pass