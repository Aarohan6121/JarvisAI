def system_report():
    try:
        import psutil
        cpu_usage = psutil.cpu_percent(interval=0.1)
            
        ram_info = psutil.virtual_memory()
        ram_usage = ram_info.percent
            
        return f"All engines operational, sir. Current CPU utilization is at {cpu_usage} percent, and virtual memory usage is at {ram_usage} percent."
    except Exception:
        return "Unable to access the system core diagnostics registry, sir."

def battery_report():
    try:
        import psutil
        battery = psutil.sensors_battery()
            
        if battery is None:
            return "This system does not detect an internal battery unit, sir. It appears to be running on direct wall power."
                
        percent = battery.percent
        plugged = battery.power_plugged
            
        if plugged:
            return f"Main battery core is currently at {percent} percent and actively charging, sir."
        else:
            return f"Main battery core is at {percent} percent capacity, discharging, sir."
    except Exception:
        return "I failed to poll the hardware power management registry, sir."
    
def weather_report():
    import webbrowser
    try:
        webbrowser.open("https://windy.com")
        return "Opening the latest weather updates, sir."
    except Exception:
        return "Could not load the web page."
    
def open_gemini():
    import webbrowser
    try:
        webbrowser.open("https://gemini.google.com/app")
        return "Initializing data link with the Gemini network core, sir. Interface loading now."
    except Exception:
        return "Could not load the web page."

def open_youtube():
    import webbrowser
    try:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube. Enjoy your streaming, sir."
    except Exception:
        return "Could not load the web page."

def search_google(query):
    import webbrowser
    try:
        search_term = query.replace("search google for", "").replace("search for", "").strip()
        url = f"https://www.google.com/search?q={search_term}"
        webbrowser.open(url)
        return f"Searching Google for {search_term}, sir."
    except Exception:
        return "I encountered an error trying to connect to the browser engine."

def open_settings():
    import subprocess
    try:
        subprocess.Popen('start ms-settings:', shell=True)
        return "Accessing system settings configuration panel, sir."
    except Exception:
        return "Failed to open Windows settings."
    
def open_task_manager():
    import subprocess
    try:
        subprocess.Popen('taskmgr', shell=True)
        return "Opening Task Manager, sir. Displaying active system processes."
    except Exception:
        return "Unable to access the task manager at this time."
    
def open_vscode():
    import subprocess
    try:
        subprocess.Popen('code', shell=True)
        return "Initializing Visual Studio Code. Happy programming, sir."
    except Exception:
        return "I couldn't launch VS Code. Please verify it is added to your system PATH."

def open_media_player():
    import subprocess
    try:
        subprocess.Popen('start mswindowsmusic:', shell=True)
        return "Opening your media player, sir."
    except Exception:
        return "Could not launch media player, sir."
    
def open_chrome():
    import subprocess
    try:
        subprocess.Popen('start chrome', shell=True)
        return "Accessing the web browser now, sir."
    except Exception:
        return "Chrome executable not found in system environment paths, sir."
    
def open_file_explorer():
    import subprocess
    try:
        subprocess.Popen('explorer.exe')
        return "Opening File Explorer, sir."
    except Exception:
        return "Unable to launch File Explorer at the moment, sir."

def get_time():
    from datetime import datetime
    current_time = datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}."