import os
from datetime import datetime
from dotenv import load_dotenv
from google import genai


load_dotenv()
client = genai.Client()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    api_key = input("paste your api key :").strip()

client = genai.Client(api_key = api_key)
MODEL_NAME = "gemini-3.5-flash-lite"


def generate_notes(topic):
    prompt = (
        f"Explain '{topic}' for CSE student in 5 simple bullet points. "
        "Keep the English clear, short, and easy to revise before exams."
    )
    response = client.models.generate_content(
        model = MODEL_NAME,
        contents = prompt
    )
    return response.text


def generate_quiz(topic):
    prompt = (
            f"Create 3 beginner-friendly MCQ quiz questions on '{topic}'. "
            "Give 4 options (A, B, C, D) for each question, and list the correct answers at the very bottom."
    )
    response = client.models.generate_content(
            model = MODEL_NAME,
            contents = prompt
    )
    return response.text


def save_to_file(topic, type, content):
    today = datetime.now().strftime("%y-%m-%d")
    safe_topic = topic.lower().replace(" ","_")
    file_name = f"{safe_topic}_{type}_{today}.txt"

    with open(file_name, "w", encoding = "utf-8") as file:
        file.write(f"Topic: {topic}\nType: {type.upper()}\nDate: {today}\n")
        file.write("-" * 45 + "\n\n")
        file.write(content)
    print(f"\nSaved successfully as: {file_name}")


def main():
    print("=" * 45)
    print(" Study Notes & Quiz Assistant (Gemini AI)")
    print("=" * 45)

    while True:
        print("\nChoose an option:")
        print("1. Generate Study Notes")
        print("2. Generate MCQ Quiz")
        print("3. Exit")
        
        choice = input("\nEnter 1, 2, or 3: ").strip()

        if choice == "3":
            print("Good luck with your studies! Bye.")
            break
        if choice not in ("1", "2"):
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue

        topic = input("Enter your topic (e.g., Python loops, SQL joins): ").strip()
        if not topic:
            print("Topic cannot be empty.")
            continue

        print("\nGenerating... please wait.")

        if choice == "1":
            result = generate_notes(topic)
            type = "notes"
        else:
            result = generate_quiz(topic)
            type = "quiz"

        print("\n" + "-" * 45, "\n")
        print(result)
        print("\n","-" * 45)

        save_choice = input("\nSave this to a .txt file? (y/n):").strip().lower()
        if save_choice == "y":
            save_to_file(topic, type, result)

if __name__ == "__main__":
    main()
