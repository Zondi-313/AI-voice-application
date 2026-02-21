import speech_recognition as sr
import pyttsx3
from googletrans import Translator

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def text_to_speech(text):
    text=input("Enter your text: ")
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        audio=r.listen(source)

    try:
        text=r.recognize_google(audio, language='en-US')
        print(f"You said: {text}") 
    except:
        print("Sorry could not recognize your voice")

def translate_text():
    languages= {
        "1": ("French", "fr"),
        "2": ("Spanish", "es"),
        "3": ("Chinese (Simplified)", "zh-cn"),
        "4": ("Japanese", "ja"),
        "5": ("Swahili", "sw"),
        "6": ("Yoruba", "yo"),
        "7": ("Igbo", "ig"),
        "8": ("Hausa", "ha")
    }
    print("Select a language to translate to:")
    for key, value in languages.items():
        print(f"{key}. {value[0]}")
    choice = input("Select a language")
    target_language = languages.get(choice,("Spanish", "es"))

    text=input("Enter your text: ")
    translator=Translator()
    translated=translator.translate(text,dest=target_language[1])
    print(f"Translated text: {translated.text}")

def main():
    while True:
        print("\nSelect mode:")
        print("1. Text to Speech")
        print("2. Speech to Text")
        print("3. Translate Text")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            text_to_speech()
        elif choice == "2":
            speech_to_text()
        elif choice == "3":
            translate_text()
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()