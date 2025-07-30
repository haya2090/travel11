import openai
import pyttsx3
import speech_recognition as sr
import requests
import wikipedia
import datetime
import webbrowser
import subprocess
import json
import os

# --- CONFIGURATION ---
OPENAI_API_KEY = "sk-..."  # <-- Replace with your real OpenAI API key
OPENWEATHER_API_KEY = "..."  # <-- (Optional) For weather, get from openweathermap.org

openai.api_key = OPENAI_API_KEY
ASSISTANT_NAME = "Zaro"
USER_MEMORY_FILE = "zaro_user_memory.json"

# --- Session memory ---
if os.path.exists(USER_MEMORY_FILE):
    with open(USER_MEMORY_FILE, "r") as f:
        user_memory = json.load(f)
else:
    user_memory = {}

def save_memory():
    with open(USER_MEMORY_FILE, "w") as f:
        json.dump(user_memory, f)

# --- TTS engine (male voice) ---
engine = pyttsx3.init()
voices = engine.getProperty('voices')
male_voice_found = False
for v in voices:
    if "male" in v.name.lower() or "male" in v.id.lower():
        engine.setProperty('voice', v.id)
        male_voice_found = True
        break
if not male_voice_found:
    engine.setProperty('voice', voices[0].id)  # fallback

def speak(text):
    print(f"{ASSISTANT_NAME}: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)
        except Exception as e:
            print(f"Microphone error: {e}")
            return input("Type your command (or 'exit' to quit): ")
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command
    except Exception as e:
        print(f"Voice input error: {e}")
        return input("Type your command (or 'exit' to quit): ")

def detect_emotion(text):
    sad_words = ["sad", "depressed", "unhappy", "down", "cry", "upset"]
    angry_words = ["angry", "mad", "furious", "annoyed", "irritated"]
    happy_words = ["happy", "excited", "joyful", "great", "awesome"]
    for word in sad_words:
        if word in text.lower():
            return "sad"
    for word in angry_words:
        if word in text.lower():
            return "angry"
    for word in happy_words:
        if word in text.lower():
            return "happy"
    return "neutral"

def remember_user(key, value):
    user_memory[key] = value
    save_memory()

def recall_user(key):
    return user_memory.get(key, "")

def handle_device_commands(command):
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google."
    elif "open notepad" in command:
        subprocess.Popen(['notepad.exe'])
        return "Opening Notepad."
    elif "open calculator" in command:
        subprocess.Popen(['calc.exe'])
        return "Opening Calculator."
    elif "open" in command and (".com" in command or ".org" in command or ".net" in command):
        words = command.split()
        for word in words:
            if any(ext in word for ext in [".com", ".org", ".net"]):
                url = word if word.startswith("http") else "https://" + word
                webbrowser.open(url)
                return f"Opening {url}."
    return None

def get_weather(city):
    if not OPENWEATHER_API_KEY or city == "your city":
        return "Weather API key not set or city not specified."
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    try:
        data = requests.get(url).json()
        if data.get("cod") == 200:
            desc = data["weather"][0]["description"]
            temp = data["main"]["temp"]
            result = f"The weather in {city} is {desc} with a temperature of {temp}°C."
            return result
        else:
            return f"Sorry, I couldn't find the weather for {city}."
    except Exception:
        return "Sorry, I couldn't get the weather right now."

def get_time():
    now = datetime.datetime.now()
    return now.strftime("It's %A, %B %d, %Y, %I:%M %p.")

def get_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except Exception as e:
        return f"Sorry, I couldn't find information about {query}."

def ask_zaro(prompt, memory=""):
    try:
        system_prompt = (
            f"You are {ASSISTANT_NAME}, a helpful, friendly, and confident male-voiced AI assistant. "
            "Always reply clearly, conversationally, and naturally, like a real human assistant. "
            "Give concise, direct answers and speak with warmth and personality. "
            "You can help with studies, health, weather, apps, general knowledge, and more."
            f" User memory: {memory}"
        )
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            max_tokens=400,
            temperature=0.7,
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"Sorry, I couldn't reach my knowledge servers: {e}"

def main():
    speak(f"Hello! I am {ASSISTANT_NAME}, your personal AI assistant. How can I help you today?")
    while True:
        command = listen()
        if not command:
            continue
        if any(word in command.lower() for word in ["exit", "quit", "goodbye", "stop"]):
            speak("Goodbye! Have a great day.")
            break

        # Device/App/Web commands
        device_response = handle_device_commands(command)
        if device_response:
            speak(device_response)
            continue

        # Name memory
        if "my name is" in command.lower():
            name = command.lower().split("my name is")[-1].strip().capitalize()
            remember_user("name", name)
            speak(f"Nice to meet you, {name}!")
            continue
        if "what is my name" in command.lower() or "what's my name" in command.lower():
            name = recall_user("name")
            if name:
                speak(f"Your name is {name}.")
            else:
                speak("I don't know your name yet. Please tell me by saying 'My name is ...'")
            continue

        # Weather
        if "weather" in command.lower():
            for word in ["in", "of", "at"]:
                if word in command.lower():
                    city = command.lower().split(word)[-1].strip().capitalize()
                    break
            else:
                city = recall_user("city") or "your city"
            remember_user("city", city)
            answer = get_weather(city)
            speak(answer)
            continue

        # Time/Date
        if "time" in command.lower() or "date" in command.lower():
            answer = get_time()
            speak(answer)
            continue

        # Wikipedia
        if "who is" in command.lower() or "what is" in command.lower() or "tell me about" in command.lower():
            topic = command.lower().replace("who is", "").replace("what is", "").replace("tell me about", "").strip()
            answer = get_wikipedia(topic)
            speak(answer)
            continue

        # Emotion detection
        emotion = detect_emotion(command)
        memory = json.dumps(user_memory)
        answer = ask_zaro(command, memory=memory)
        if emotion == "sad":
            answer += " I'm here for you. Remember, things will get better."
        elif emotion == "angry":
            answer += " Take a deep breath. Let's try to solve the problem together."
        elif emotion == "happy":
            answer += " I'm glad to hear you're feeling good!"
        speak(answer)

if __name__ == "__main__":
    main()
