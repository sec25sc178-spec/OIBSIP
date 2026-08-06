# Python Voice Assistant (OIBSIP Internship Project)

A beginner-tier Python-based Voice Assistant that captures spoken commands through a microphone, transcribes them using Google Speech Recognition, performs requested actions, and responds using Text-to-Speech (TTS) synthesized feedback.

---

## 📂 Project Hierarchy Info

- **Internship Track:** Python Programming
- **Task Number:** Task 1
- **Folder Structure Format:** `OIBSIP/Python-Task1-VoiceAssistant/`

---

## ✨ Features Implemented (Beginner Tier)

1. **Voice Input Capture:** Uses the `speech_recognition` library to record audio from your microphone and transcribe it via Google Speech API.
2. **Predefined Greetings:** Responds dynamically to commands like "hello" or "hi" with a welcoming reply.
3. **Current Time & Date:** Retrieves the system date and time using the `datetime` module and reads it back clearly.
4. **Web Search Integration:** Performs Google searches by opening your default web browser (`webbrowser` module) with search parameters provided via voice.
5. **Graceful Error Handling:** If the speech is unrecognized or the API is unreachable, it prompts the user to repeat the command.
6. **Text-to-Speech (TTS):** Converts all system responses to spoken audio using the `pyttsx3` offline speech engine.
7. **Hybrid/Keyboard Fallback:** Automatically switches to keyboard input mode if a microphone is not connected or initialized, allowing testing on any environment.

---

## 🛠️ Setup & Installation Instructions

To run this voice assistant on your system, please make sure Python is installed, then complete the following steps in your terminal or VS Code command line.

### Step 1: Install Audio/Speech Recognition Prerequisites
`SpeechRecognition` requires PyAudio to interact with your microphone.
- **Windows:**
  ```bash
  pip install pipwin
  pipwin install pyaudio
  ```
  *Alternatively, try directly installing via pip:*
  ```bash
  pip install pyaudio
  ```
- **macOS:**
  ```bash
  brew install portaudio
  pip install pyaudio
  ```
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt-get install python3-pyaudio portaudio19-dev
  pip install pyaudio
  ```

### Step 2: Install Python Packages
Install the required packages using pip:
```bash
pip install SpeechRecognition pyttsx3
```

### Step 3: Run the Application
Navigate to the project directory and run:
```bash
python voice_assistant.py
```

---

## 🎙️ Sample Commands to Try

- **Greetings:** Say `"Hello"` or `"Hi assistant"`
- **Time/Date:** Say `"What is the time?"` or `"Tell me the date"`
- **Web Search:** Say `"Google search"` or `"Search the web"`. The assistant will then ask you what topic to search for; speak your topic (e.g. `"artificial intelligence"`), and it will automatically open your default browser.
- **Stop/Exit:** Say `"Stop"`, `"Exit"`, `"Quit"`, or `"Bye"` to shut down the assistant.
