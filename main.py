import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

import io
import time
import asyncio
import threading
from colorama import init, Fore, Style
from dotenv import load_dotenv
from groq import Groq
import speech_recognition as sr
import pygame
import edge_tts
import tools

load_dotenv()
init(autoreset=True)

VOICE_NAME = "en-GB-RyanNeural"    
SPEED_MODIFIER = "+20%" 

if not pygame.mixer.get_init():
    pygame.mixer.init()

recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 1.2        
recognizer.non_speaking_duration = 0.8

try:
    groq_client = Groq()
except Exception as e:
    print(f"{Fore.RED}{Style.BRIGHT}Warning:{Style.RESET_ALL} Groq Client failed to initialize. Error: {e}")
    groq_client = None

def ask_groq(query):
    if not groq_client:
        return "I apologize, sir. My connection to the cloud brain is currently offline."
        
    try:
        system_prompt = (
            "You are Jarvis, a highly advanced, intelligent, and fiercely loyal AI assistant "
            "created to help your master. Keep your responses short, concise, and clear so they "
            "are easy to speak out loud and be straight-forward. Address the user with respect, "
            "using terms like 'sir'. Do not use markdown formatting like stars or bullet points "
            "in your reply. Your main goal is to deliver highly accurate answers while staying "
            "strictly under a tight token budget. Plan your response length before generating "
            "text; if a full explanation is too long, prioritize a short, high-level summary "
            "over an unfinished, cut-off sentence."
        )

        completion = groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            model="llama-3.1-8b-instant", 
            max_tokens=100,
            temperature=0.3
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print(f"{Fore.RED}{Style.BRIGHT}Groq API Error:{Style.RESET_ALL} {e}")
        return "System core exception encountered while connecting to the neural network, sir."

def say(text):
    text_to_speak = str(text).strip()
    print(f"{Fore.CYAN}{Style.BRIGHT}Jarvis:{Style.RESET_ALL} {text_to_speak}")
    
    async def generate_voice_stream():
        communicate = edge_tts.Communicate(text_to_speak, VOICE_NAME, rate=SPEED_MODIFIER)
        audio_data = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data += chunk["data"]
        return audio_data
        
    try:
        audio_bytes = asyncio.run(generate_voice_stream())
        audio_stream = io.BytesIO(audio_bytes)
        
        pygame.mixer.music.load(audio_stream)
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            time.sleep(0.02) 
            
        pygame.mixer.music.unload()
        
    except Exception as e:
        print(f"{Fore.RED}{Style.BRIGHT}Voice Output Error:{Style.RESET_ALL} {e}")

def takeCommand():
    print(f"\n{Style.DIM}Listening...")
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.2)
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=8)
            
        print(f"{Style.DIM}Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"{Fore.GREEN}{Style.BRIGHT}User:{Style.RESET_ALL} {query}")
        return query.lower()
            
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return "none"
    except Exception as e:
        print(f"{Fore.RED}{Style.BRIGHT}An error occurred with mic:{Style.RESET_ALL} {e}")
        return "none"

def reply_logic(query):
    words = query.split()

    if "hello" in words or "hi" in words or query.strip() == "hi":
        return "At your service, sir. Systems are fully stabilized and ready for your command."
        
    elif "how are you" in query:
        return "All diagnostics are reporting optimal performance, sir. Thank you for checking in."
        
    elif "name" in query:
        return "I am Jarvis. Your personal artificial intelligence companion, configured specifically to assist you."
        
    elif "time" in query:
        return tools.get_time()

    elif "open file explorer" in query or "open files" in query:
        return tools.open_file_explorer()

    elif "open terminal" in query or "open command prompt" in query or "open cmd" in query:
        return tools.open_terminal()

    elif "open chrome" in query or "open browser" in query:
        return tools.open_chrome()

    elif "open vscode" in query or "open code" in query:
        return tools.open_vscode()

    elif "open media player" in query or "open music player" in query:
        return tools.open_media_player()
        
    elif "open task manager" in query:
        return tools.open_task_manager()

    elif "open settings" in query:
        return tools.open_settings()
    
    elif "open control panel" in query or "open controlpanel" in query:
        return tools.open_controlpanel()
        
    elif "search google for" in query or "search for" in query:
        return tools.search_google(query)

    elif "open youtube" in query:
        return tools.open_youtube()

    elif "open monkeytype" in query or "open monkey type" in query:
         return tools.open_monkeytype()

    elif "open gemini" in query:
        return tools.open_gemini()

    elif "weather" in query:
        return tools.weather_report()
    
    elif "system status" in query or "diagnostic report" in query or "cpu usage" in query or "system report" in query or "system information" in query:
        return tools.system_report()

    elif "battery status" in query or "battery level" in query or "power status" in query:
        return tools.battery_report()
    
    elif "calculate" in query or "what is" in query or any(op in query for op in ["plus", "minus", "into", "times", "divided by"]):
        return tools.calculator(query)

    else:
        return ask_groq(query)

def run_intro(event_flag):
    say("System online. Hello, I am Jarvis. How can I help you today, sir?")
    event_flag.set() 

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"""{Fore.CYAN}{Style.BRIGHT}
    ██████╗   █████╗  ██████╗  ██║   ██║ ██║ ███████╗     █████╗  ██║
    ╚═══██║  ██╔══██╗ ██╔══██╗ ██║   ██║ ██║ ██╔════╝    ██╔══██╗ ██║
        ██║  ███████║ ██████╔╝ ██║   ██║ ██║ ███████╗    ███████║ ██║
   ██   ██║  ██╔══██║ ██╔══██║ ╚██╗ ██╔╝ ██║ ╚════██║    ██╔══██║ ██║
   ╚██████╔╝ ██║  ██║ ██║  ██║  ╚████╔╝  ██║ ███████║    ██║  ██║ ██║
    ╚═════╝  ╚═╝  ╚═╝ ╚═╝  ╚═╝   ╚═══╝   ╚═╝ ╚══════╝    ╚═╝  ╚═╝ ╚═╝{Style.RESET_ALL}""") 
    
    intro_done = threading.Event()
    
    threading.Thread(target=run_intro, args=(intro_done,), daemon=True).start()
    intro_done.wait()
    
    while True:
        user_query = takeCommand()
        
        if user_query == "none" or not user_query.strip():
            time.sleep(0.2)
            continue
            
        if "exit" in user_query or "stop" in user_query or "bye" in user_query:
            say("Goodbye! Powering down now.")
            break
            
        bot_reply = reply_logic(user_query)
        say(bot_reply)