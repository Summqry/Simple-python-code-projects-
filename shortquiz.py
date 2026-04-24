questions = [
    {"question": "What is 2+2?", "a": "3", "b": "4", "c": "5", "answer": "b"},
    {"question": "What is your favorite game?", "a": "GTA V", "b": "Mobile Legends", "c": "Crossfire", "answer": "a"},
    {"question": "What is the capital of Philippines?", "a": "Cebu", "b": "Davao", "c": "Manila", "answer": "c"},
    {"question": "What language runs on a browser?", "a": "Python", "b": "JavaScript", "c": "Java", "answer": "b"},
    {"question": "Which Linux distro is built for penetration testing?", "a": "Ubuntu", "b": "Kali Linux", "c": "Fedora", "answer": "b"},
]

score = 0

for q in questions:
    print(q["question"])
    print("A:", q["a"])
    print("B:", q["b"])
    print("C:", q["c"])
    choice = input("Your answer: ").lower()
    if choice == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong.")

total = len(questions)
print(f"You got {score}/{total} ({score/total*100:.0f}%)")