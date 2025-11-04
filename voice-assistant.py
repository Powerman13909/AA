import speech_recognition as sr
import pyttsx3
from datetime import datetime
from gtts import gTTS
import pygame
import io
import random


def speak_live(text, lang='en', slow=False):
   try:
       tts = gTTS(text=text, lang=lang, slow=slow)
       fp = io.BytesIO()
       tts.write_to_fp(fp)
       fp.seek(0)  
       pygame.mixer.init()
       pygame.mixer.music.load(fp, 'mp3')
       pygame.mixer.music.play()
       while pygame.mixer.music.get_busy():
           pygame.time.Clock().tick(10)
       pygame.mixer.quit()
   except Exception as e:
        print(f"An error occurred: {e}")


def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now..")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("Could not understand")
        except sr.RequestError as e:
            print(f"Api error :{e}")
    return ""     
def respond_to_command(command):
    if "hello" in command:
        speak_live("Hi there. How can I help you")
    elif "your name" in command:
        speak_live("I am your python voice assistant")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak_live(f"The time is {now}")
    elif "date" in command:
        today = datetime.now().strftime("%B %d, %Y")
        speak_live(f"Today is {today}")
    elif "my name is" in command:
        user_name = command.split("my name is")[-1].strip().capitalize()
        speak_live(f"Nice to meet you, {user_name}!")
    elif "fact" in command:
        facts = [
            "Honey never spoils.",
            "Bananas are berries, but strawberries aren’t.",
            "Octopuses have three hearts and blue blood.",
            "A day on Venus is longer than a year on Venus.",
            "Your stomach gets a new lining every 3–4 days to prevent self-digestion.",
            "The Eiffel Tower grows about 15 cm taller in summer due to heat expansion.",
            "Sloths can hold their breath longer than dolphins (up to 40 minutes).",
            "There are more stars in the universe than grains of sand on Earth’s beaches.",
            "You can’t hum while holding your nose closed.",
            "A group of flamingos is called a 'flamboyance'."
        ]
        speak_live(random.choice(facts))
    elif "exit" in command or "stop" in command:
        speak_live("Goodbye")
        return False
    else:
        speak_live("I'm not sure how to help with that")
    return True

def main():
    speak_live("Voice assistant activated please say something")    
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break
        
if __name__ == "__main__":
    main()