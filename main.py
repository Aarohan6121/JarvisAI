import os
import tools
from groq import Groq
from dotenv import load_dotenv
from colorama import init, Fore, Style

load_dotenv()
init(autoreset=True)
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

VOICE_NAME = "en-GB-RyanNeural"    
SPEED_MODIFIER = "+20%" 

try:
    groq_client = Groq()
except Exception as e:
    print(f"{Fore.RED}{Style.BRIGHT}Warning:{Style.RESET_ALL} Groq Client failed to initialize. Check your API key. Error: {e}")
    groq_client = None

def ask_groq(query):
    if not groq_client:
        return "I apologize, sir. My connection to the cloud brain is currently offline."
        
    try:
        system_prompt = (
            """You are Jarvis, a highly advanced, intelligent, and fiercely loyal AI assistant 
            created to help your master. Keep your responses short, concise, and clear so they 
            are easy to speak out loud and be straight-forward. Address the user with respect,           using terms like 'sir'. Do not use markdown formatting like stars or bullet points             in your reply. Your main goal is to deliver highly accurate answers while staying          strictly under a tight token budget. Plan your response length before generating                 text; if a full explanation is too long, prioritize a short, high-level summary               over an unfinished, cut-off sentence."""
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
    import os
    import time
    import pygame
    import asyncio
    from colorama import Fore, Style

    if not pygame.mixer.get_init():
        pygame.mixer.init()

    text_to_speak = str(text).strip()
    filename = "jarvis.mp3"
    
    async def generate_voice():
        import edge_tts
        communicate = edge_tts.Communicate(text_to_speak, VOICE_NAME, rate=SPEED_MODIFIER)
        await communicate.save(filename)
        
    try:
        asyncio.run(generate_voice())
        
        pygame.mixer.music.load(filename)
        
        pygame.mixer.music.play()
        
        print(f"{Fore.CYAN}{Style.BRIGHT}Jarvis:{Style.RESET_ALL} {text_to_speak}")
        
        while pygame.mixer.music.get_busy():
            time.sleep(0.05)
            
        pygame.mixer.music.unload()
        os.remove(filename)
        
    except Exception as e:
        print(f"{Fore.CYAN}{Style.BRIGHT}Jarvis:{Style.RESET_ALL} {text_to_speak}")
        print(f"{Fore.RED}{Style.BRIGHT}Voice Output Error:{Style.RESET_ALL} {e}")

def takeCommand():
    import speech_recognition as sr

    r = sr.Recognizer()
    r.dynamic_energy_threshold = True
    r.pause_threshold = 2.0        
    r.non_speaking_duration = 1.5
    
    print(f"\n{Style.DIM}Listening...")
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.4)
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            
        print(f"{Style.DIM}Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"{Fore.GREEN}{Style.BRIGHT}User:{Style.RESET_ALL} {query}")
        return query.lower()
            
    except sr.WaitTimeoutError:
        return "none"
    except sr.UnknownValueError:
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
        
    elif "search google for" in query or "search for" in query:
        return tools.search_google(query)

    elif "open youtube" in query:
        return tools.open_youtube()

    elif "open gemini" in query:
        return tools.open_gemini()

    elif "weather" in query:
        return tools.weather_report()
    
    elif "system status" in query or "diagnostic report" in query or "cpu usage" in query:
        return tools.system_report()

    elif "battery status" in query or "battery level" in query or "power status" in query:
        return tools.battery_report()

    else:
        return ask_groq(query)

def run_intro(event_flag):
    say("System online. Hello, I am Jarvis. How can I help you today, sir?")
    event_flag.set() 

if __name__ == "__main__":
    import time
    import threading  

    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"""{Fore.CYAN}{Style.BRIGHT}
    ██████╗   █████╗  ██████╗  ██║   ██║ ██║ ███████╗     █████╗  ██║
    ╚═══██║  ██╔══██╗ ██╔══██╗ ██║   ██║ ██║ ██╔════╝    ██╔══██╗ ██║
        ██║  ███████║ ██████╔╝ ██║   ██║ ██║ ███████╗    ███████║ ██║
   ██   ██║  ██╔══██║ ██╔══██╗ ╚██╗ ██╔╝ ██║ ╚════██║    ██╔══██║ ██║
   ╚██████╔╝ ██║  ██║ ██║  ██║  ╚████╔╝  ██║ ███████║    ██║  ██║ ██║
    ╚═════╝  ╚═╝  ╚═╝ ╚═╝  ╚═╝   ╚═══╝   ╚═╝ ╚══════╝    ╚═╝  ╚═╝ ╚═╝{Style.RESET_ALL}""") 
    
    # Create an event flag to manage startup sync
    intro_done = threading.Event()
    
    # Start the voice intro in the background, passing the flag
    threading.Thread(target=run_intro, args=(intro_done,), daemon=True).start()
    
    # Force the main thread to wait until Jarvis finishes displaying his intro text
    intro_done.wait()
    
    while True:
        user_query = takeCommand()
        
        if user_query == "none" or user_query.strip() == "":
            time.sleep(1)
            continue
            
        if "exit" in user_query or "stop" in user_query or "bye" in user_query:
            say("Goodbye! Powering down now.")
            break
            
        bot_reply = reply_logic(user_query)
        
        time.sleep(0.05)
        
        say(bot_reply)