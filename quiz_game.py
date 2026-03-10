import time

def ask_question(question, correct_answer, points):
    """Function to ask a question and check the answer"""
    answer = input(question)
    if answer.lower().strip() == correct_answer.lower():
        print("✅ Correct!")
        return points
    else:
        print(f"❌ Incorrect! The correct answer is: {correct_answer}")
        return 0

def display_welcome():
    """Display welcome message and get user's choice"""
    print("=" * 40)
    print("     WELCOME TO THE ULTIMATE QUIZ")
    print("=" * 40)
    
    while True:
        playing = input("Do you want to play? (yes/no): ").lower().strip()
        if playing in ['yes', 'y']:
            print("Great! Let's test your knowledge!\n")
            return True
        elif playing in ['no', 'n']:
            print("Maybe next time! Goodbye!")
            return False
        else:
            print("Please enter 'yes' or 'no'")

def show_score(score, total_questions, max_possible_score):
    """Display the final score and performance message"""
    print("\n" + "=" * 40)
    print("            QUIZ COMPLETED!")
    print("=" * 40)
    
    percentage = (score / max_possible_score) * 100
    
    print(f"📊 Your Score: {score} out of {max_possible_score} points")
    print(f"📈 Percentage: {percentage:.1f}%")
    print(f"✅ Correct answers: {score//2} out of {total_questions}")
    
    # Performance message based on score
    if percentage >= 80:
        print("🏆 Excellent! You're a quiz champion!")
    elif percentage >= 60:
        print("👍 Good job! You know your stuff!")
    elif percentage >= 40:
        print("📚 Not bad! Keep learning!")
    else:
        print("💪 Keep practicing! You'll get better!")

# Main program
if display_welcome():
    # Quiz questions stored in a list of dictionaries - NEW QUESTIONS!
    questions = [
        {
            "question": "What is the capital of France? ",
            "answer": "paris",
            "points": 1
        },
        {
            "question": "Which planet is known as the Red Planet? ",
            "answer": "mars", 
            "points": 2
        },
        {
            "question": "Who painted the Mona Lisa? ",
            "answer": "leonardo da vinci",
            "points": 2
        },
        {
            "question": "What is the largest ocean on Earth? ",
            "answer": "pacific ocean",
            "points": 2
        },
        {
            "question": "In what year did World War II end? ",
            "answer": "1945",
            "points": 2
        },
        {
            "question": "What is the hardest natural substance on Earth? ",
            "answer": "diamond",
            "points": 1
        },
        {
            "question": "Who wrote 'Romeo and Juliet'? ",
            "answer": "william shakespeare",
            "points": 2
        },
        {
            "question": "What is the smallest prime number? ",
            "answer": "2",
            "points": 3
        },
        {
            "question": "Which country is home to the kangaroo? ",
            "answer": "australia",
            "points": 1
        },
        {
            "question": "Bonus: How many bones are in the adult human body? ",
            "answer": "206",
            "points": 3
        }
    ]
    
    score = 0
    total_questions = len(questions)
    max_possible_score = sum(q["points"] for q in questions)
    
    print(f"📝 Total Questions: {total_questions}")
    print(f"🎯 Maximum Score: {max_possible_score} points")
    print("⏰ Take your time with each question!")
    print("-" * 40)
    
    # Ask each question
    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i} of {total_questions}:")
        score += ask_question(q["question"], q["answer"], q["points"])
        time.sleep(1)  # Small delay between questions
    
    # Show final score
    show_score(score, total_questions, max_possible_score)
    
    # Ask if they want to play again
    print("\n" + "-" * 40)
    play_again = input("Would you like to play again? (yes/no): ").lower().strip()
    if play_again in ['yes', 'y']:
        print("\n" * 2)  # Clear some space
        exec(open(__file__).read())  # Restart the quiz
    else:
        print("Thanks for playing! 👋")