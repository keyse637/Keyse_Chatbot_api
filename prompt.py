import requests
from urllib.parse import quote

print("Hello my name is Keyse, merry christmas!!!")

print("Ask the AI anything.\n")

while True:
    question = input("You: ")

    if question.lower() == "quit":
        break

    response = requests.get("https://text.pollinations.ai/" + quote(question))


    print("AI:", response.text)
    print()