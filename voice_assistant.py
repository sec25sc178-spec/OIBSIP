import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sys
import os

# Initialize the Text-to-Speech (TTS) engine
try:
    engine = pyttsx3.init()
    # Configure the voice properties
    voices = engine.getProperty('voices')
    # Use the first voice (typically a male voice) or second (typically female)
    if voices:
        engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 175)  # Speed of speech
except Exception as e:
    print(f"Warning: Could not initialize pyttsx3 TTS engine: {e}")
    engine = None

def speak(text):
    """
    Speaks the provided text using pyttsx3 and prints it to the console.
    """
    print(f"Assistant: {text}")
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Error playing audio: {e}")

def get_time_and_date():
    """
    Returns the current time and date as a readable string.
    """
    now = datetime.datetime.now()
    current_time = now.strftime("%I:%M %p")  # e.g., 04:30 PM
    current_date = now.strftime("%A, %B %d, %Y")  # e.g., Wednesday, August 05, 2026
    return f"Today is {current_date}, and the current time is {current_time}."

def listen():
    """
    Captures voice input from the microphone and uses Google Speech Recognition 
    to transcribe it. Falls back to manual text input if speech recognition fails 
    or if microphone is unavailable.
    """
    recognizer = sr.Recognizer()
    
    # Adjust for ambient noise and listen
    try:
        with sr.Microphone() as source:
            print("\nListening... (Speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print(f"User (Voice): {query}")
        return query.lower()
        
    except sr.WaitTimeoutError:
        print("Listening timed out. No speech detected.")
        return ""
    except sr.UnknownValueError:
        speak("I'm sorry, I couldn't understand that. Could you please repeat?")
        return ""
    except sr.RequestError as e:
        speak("I'm having trouble accessing the speech recognition service.")
        print(f"API Error: {e}")
        return ""
    except Exception as e:
        # Fallback to keyboard input if no microphone is found or other errors occur
        print(f"\n[Microphone/Audio System not available or error: {e}]")
        print("Switching to Text Input Mode (Type your command below).")
        query = input("User (Text): ")
        return query.lower()

def perform_search():
    """
    Asks the user what they want to search for, listens for their topic,
    and opens a web browser with the Google search results.
    """
    speak("What topic would you like to search for?")
    topic = listen()
    while not topic:
        speak("I didn't catch that. Please specify the search topic again.")
        topic = listen()
    
    if "cancel" in topic or "stop" in topic:
        speak("Web search cancelled.")
        return
        
    url = f"https://www.google.com/search?q={topic}"
    speak(f"Opening web browser and searching for {topic}.")
    webbrowser.open(url)

def main():
    speak("Hello! I am your personal voice assistant. How can I help you today?")
    
    while True:
        command = listen()
        
        # If the returned command is empty, continue to the next loop iteration
        if not command:
            continue
            
        # 1. Predefined greeting response
        if "hello" in command or "hi" in command:
            speak("Hello there! It is nice to meet you. What can I do for you today?")
            
        # 2. Tell the current time and date
        elif "time" in command or "date" in command:
            response = get_time_and_date()
            speak(response)
            
        # 3. Perform a web search
        elif "search" in command or "google" in command or "web" in command:
            perform_search()
            
        # 4. Exit / Stop commands
        elif "exit" in command or "stop" in command or "bye" in command or "quit" in command:
            speak("Goodbye! Have a wonderful day.")
            break
            
        # 5. Fallback for unrecognized commands
        else:
            speak("I received your command, but I don't know how to perform that action yet. You can ask me to say hello, tell the time, or search the web.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAssistant stopped by user.")
        sys.exit(0)
