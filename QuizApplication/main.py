import json
import os
import random

BASE_DIR = os.path.dirname(__file__)
QUESTIONS_FILE = os.path.join(BASE_DIR, 'questions.json')


def load_questions():
    if not os.path.exists(QUESTIONS_FILE):
        return []
    with open(QUESTIONS_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)


def ask_question(question, number):
    print(f"\nQuestion {number}: {question['text']}")
    for idx, option in enumerate(question['choices'], start=1):
        print(f"  {idx}. {option}")
    while True:
        answer = input('Your answer (enter the number): ').strip()
        if answer.isdigit() and 1 <= int(answer) <= len(question['choices']):
            return int(answer) - 1
        print('Please enter a valid option number.')


def run_quiz(questions):
    score = 0
    random.shuffle(questions)
    for idx, question in enumerate(questions, start=1):
        selected = ask_question(question, idx)
        if selected == question['answer']:
            score += 1
            print('Correct!')
        else:
            correct_choice = question['choices'][question['answer']]
            print(f"Wrong. The correct answer was: {correct_choice}")
    print('\nQuiz complete!')
    print(f'Your score: {score} / {len(questions)}')


def main():
    questions = load_questions()
    if not questions:
        print('No questions found. Please add questions to questions.json.')
        return
    while True:
        print('\n=== Quiz Application ===')
        print('1. Start quiz')
        print('2. View questions count')
        print('3. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            run_quiz(questions.copy())
        elif choice == '2':
            print(f'There are {len(questions)} questions available.')
        elif choice == '3':
            print('Thanks for playing!')
            break
        else:
            print('Invalid selection. Try again.')


if __name__ == '__main__':
    main()
