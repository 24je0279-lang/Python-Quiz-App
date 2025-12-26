# Simple Python Quiz App

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["1. Delhi", "2. Mumbai", "3. Bangalore", "4. Chennai"],
        "answer": "1"
    },
    {
        "question": "What is 5 + 7?",
        "options": ["1. 10", "2. 12", "3. 11", "4. 13"],
        "answer": "2"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["1. Python", "2. HTML", "3. C++", "4. JavaScript"],
        "answer": "2"
    }
]

def run_quiz():
    score = 0
    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)
        ans = input("Enter the option number: ")
        if ans == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
    print(f"\nQuiz finished! Your score: {score}/{len(questions)}")

if __name__ == "__main__":
    print("Welcome to the Python Quiz App!")
    run_quiz()
