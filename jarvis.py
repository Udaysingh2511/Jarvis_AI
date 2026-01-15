

# # =======================================================================================



# import pyttsx3
# import speech_recognition as sr
# import webbrowser
# import datetime
# import pywhatkit
# import subprocess
# import os
# import shutil
# import pyautogui
# import re
# import time
# import pyjokes

# def sptext():
#     recognizer = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         recognizer.adjust_for_ambient_noise(source)
#         audio = recognizer.listen(source)
#         try:
#             print("Recognizing...")
#             data = recognizer.recognize_google(audio)
#             print("Heard:", data)
#             return data
#         except sr.UnknownValueError:
#             print("Not Understand")
#             return ""

# def speechtx(x):
#     engine = pyttsx3.init()
#     voices = engine.getProperty('voices')
#     if len(voices) > 1:
#         engine.setProperty('voice', voices[1].id)
#     engine.setProperty('rate', 130)
#     engine.say(x)
#     engine.runAndWait()

# # ----------- YouTube Controls -----------
# def control_youtube(command):
#     # Pause / Resume
#     if "pause" in command or "stop youtube" in command:
#         pyautogui.press("k")
#         speechtx("Video paused")
#         return True
#     if "resume" in command or "play youtube" in command:
#         pyautogui.press("k")
#         speechtx("Video resumed")
#         return True

#     # Forward / Backward (dynamic)
#     match = re.search(r"(forward|backward|rewind)\s+(\d+)(?:\s*(minute|minutes|second|seconds)?)?", command)
#     if match:
#         direction = match.group(1)
#         amount = int(match.group(2))
#         unit = match.group(3) or "seconds"

#         if "min" in unit:
#             amount *= 60

#         steps = amount // 10
#         key = "l" if direction == "forward" else "j"

#         for _ in range(steps):
#             pyautogui.press(key)
#             time.sleep(0.05)

#         speechtx(f"Moved {direction} {amount} seconds")
#         return True

#     return False

# # ----------- App IDs -----------
# UWP_APP_IDS = {
#     "whatsapp": "5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
#     "calculator": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
#     "camera": "Microsoft.WindowsCamera_8wekyb3d8bbwe!App",
#     "photos": "Microsoft.Windows.Photos_8wekyb3d8bbwe!App",
#     "mail": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.mail",
#     "calendar": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.calendar",
#     "spotify": "SpotifyAB.SpotifyMusic_zpdnekdrzrea0!Spotify",
#     "edge": "Microsoft.MicrosoftEdge_8wekyb3d8bbwe!MicrosoftEdge"
# }

# KNOWN_EXES = {
#     "whatsapp": ["WhatsApp.exe", "whatsapp.exe", "WhatsAppDesktop.exe"],
#     "chrome": ["chrome.exe"],
#     "firefox": ["firefox.exe"],
#     "vscode": ["Code.exe", "code.exe"],
#     "visual studio code": ["Code.exe", "code.exe"],
#     "notepad": ["notepad.exe"],
#     "vlc": ["vlc.exe"],
#     "spotify": ["Spotify.exe", "spotify.exe"]
# }

# COMMON_SEARCH_DIRS = [
#     os.environ.get("PROGRAMFILES", r"C:\Program Files"),
#     os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"),
#     os.path.expanduser(r"~\AppData\Local"),
#     os.path.expanduser(r"~\AppData\Local\Programs")
# ]

# def open_app_dynamic(raw_name):
#     if not raw_name:
#         return False

#     name = raw_name.lower().strip()
#     for prefix in ("open ", "please ", "launch ", "start "):
#         if name.startswith(prefix):
#             name = name[len(prefix):].strip()

#     appid = UWP_APP_IDS.get(name)
#     if appid:
#         try:
#             subprocess.Popen(["explorer.exe", f"shell:AppsFolder\\{appid}"])
#             speechtx(f"Opening {name}")
#             return True
#         except Exception as e:
#             print("UWP launch failed:", e)

#     if name == "whatsapp":
#         local_whatsapp = os.path.join(os.environ.get("LOCALAPPDATA", ""), "WhatsApp", "WhatsApp.exe")
#         if os.path.exists(local_whatsapp):
#             try:
#                 os.startfile(local_whatsapp)
#                 speechtx("Opening WhatsApp app")
#                 return True
#             except Exception as e:
#                 print("startfile whatsapp failed:", e)

#     path = shutil.which(name) or shutil.which(name + ".exe")
#     if path:
#         try:
#             subprocess.Popen(path)
#             speechtx(f"Opening {name}")
#             return True
#         except Exception as e:
#             print("shutil.which launch failed:", e)

#     candidates = KNOWN_EXES.get(name, []) + [name + ".exe"]
#     for base in COMMON_SEARCH_DIRS:
#         if not base or not os.path.exists(base):
#             continue
#         try:
#             for root, dirs, files in os.walk(base):
#                 for f in files:
#                     f_low = f.lower()
#                     if any(f_low == cand.lower() for cand in candidates):
#                         full = os.path.join(root, f)
#                         try:
#                             os.startfile(full)
#                             speechtx(f"Opening {name}")
#                             return True
#                         except Exception:
#                             try:
#                                 subprocess.Popen([full])
#                                 speechtx(f"Opening {name}")
#                                 return True
#                             except Exception:
#                                 pass
#         except Exception:
#             continue
#     try:
#         subprocess.Popen(name + ".exe")
#         speechtx(f"Trying to open {name}")
#         return True
#     except Exception:
#         pass

#     return False    
   
# def open_website_dynamic(phrase):
#     site_name = phrase.lower().strip()
#     for prefix in ("open ", "please ", "launch ", "start "):
#         if site_name.startswith(prefix):
#             site_name = site_name[len(prefix):].strip()

#     site_dict = {
#         "google": "https://www.google.com",
#         "google maps": "https://maps.google.com",
#         "gmail": "https://mail.google.com",
#         "youtube": "https://www.youtube.com",
#         "facebook": "https://www.facebook.com",
#         "instagram": "https://www.instagram.com",
#         "linkedin": "https://www.linkedin.com",
#         "twitter": "https://twitter.com",
#         "x": "https://twitter.com",
#         "whatsapp": "https://web.whatsapp.com",
#         "whatsapp web": "https://web.whatsapp.com",
#         "github": "https://github.com",
#         "stackoverflow": "https://stackoverflow.com",
#         "amazon": "https://www.amazon.in",
#         "flipkart": "https://www.flipkart.com",
#         "wikipedia": "https://www.wikipedia.org",
#     }

#     url = site_dict.get(site_name)
#     if not url:
#         guess = site_name.replace(" ", "")
#         if "." not in guess:   # agar user sirf naam bole (spotify, instagram)
#          guess = guess + ".com"
#         url = f"https://{guess}.com"

#     try:
#         webbrowser.open(url)
#         speechtx(f"Opening {site_name}")
#         return True
#     except Exception as e:
#         print("browser open failed:", e)
#         return False
    

    
    
    
    

    
    



# #     # ---------------- Spotify Auto-Play Function ----------------
# # def play_spotify_web_dynamic(song_name):
# #     if not song_name:
# #         speechtx("Please tell me the song name")
# #         return

# #     url = "https://open.spotify.com/search/" + song_name.replace(" ", "%20")
# #     webbrowser.open(url)
# #     speechtx(f"Searching {song_name} on Spotify")

# #     time.sleep(7)  # wait for the page to load

# #     try:
# #         # Screenshot of Spotify play button must be named 'play_button.png' in the same folder
# #         button_location = pyautogui.locateCenterOnScreen('play_button.png', confidence=0.8)
# #         if button_location:
# #             pyautogui.click(button_location)
# #             speechtx(f"Playing {song_name} now")
# #         else:
# #             speechtx("Could not find the play button. Please try again")
# #     except Exception as e:
# #         print("Error:", e)
# #         speechtx("Something went wrong while trying to play the song")
    


# # ---------------- Main Loop ----------------
# if __name__ == "__main__":
#     speechtx("Assistant is ready")
#     while True:
#         raw = sptext()
#         if not raw:
#             continue
#         cmd = raw.lower().strip()

#         # Basic Q&A
#         if "your name" in cmd:
#             speechtx("My name is Peter")
#             continue
#         if "how old" in cmd or "old are you" in cmd:
#             speechtx("I am three years old")
#             continue
#         if "time" in cmd or "date" in cmd:
#             now = datetime.datetime.now()
#             speechtx(now.strftime("Today is %B %d, %Y and the time is %I:%M %p"))
#             continue

#                 # Tell a joke
#         if "joke" in cmd or "make me laugh" in cmd or "tell me something funny" in cmd:
#             joke = pyjokes.get_joke()
#             print("Joke:", joke)
#             speechtx(joke)
#             continue


#         # YouTube commands
#         if any(x in cmd for x in ["pause", "resume", "forward", "backward", "rewind", "stop youtube"]):
#             controlled = control_youtube(cmd)
#             if controlled:
#                 continue

#         # Play YouTube video
#         if "play" in cmd and "youtube" in cmd:
#             song = cmd.replace("play", "").replace("on youtube", "").replace("youtube", "").strip()
#             if song:
#                 speechtx(f"Playing {song} on YouTube")
#                 pywhatkit.playonyt(song)
#             else:
#                 speechtx("Please tell me the song name")
#             continue
#         if "youtube" == cmd or cmd.endswith(" youtube"):
#             webbrowser.open("https://www.youtube.com")


#         # Play song on Spotify dynamically
#         if "play" in cmd and "spotify" in cmd:
#             song = cmd.replace("play", "").replace("on spotify", "").replace("spotify", "").strip()
#             play_spotify_web_dynamic(song)
#             continue


#         # Play song on Spotify
#         # if "play" in cmd and "spotify" in cmd:
#         #     song = cmd.replace("play", "").replace("on spotify", "").replace("spotify", "").strip()
#         #     if song:
#         #        url = "https://open.spotify.com/search/" + song.replace(" ", "%20")
#         #        webbrowser.open(url)
#         #        speechtx(f"Playing {song} on Spotify")
#         #     else:
#         #        speechtx("Please tell me the song name")
#         #     continue
    


        

#         if "spotify" == cmd or cmd.endswith(" spotify"):
#             webbrowser.open("https://open.spotify.com")
#             speechtx("Opening Spotify")
#             continue    
        
        


#             speechtx("Opening YouTube")
#             continue

#         # Try apps, else websites
#         cleaned = cmd
#         for p in ("open ", "please open ", "please ", "launch ", "start "):
#             if cleaned.startswith(p):
#                 cleaned = cleaned[len(p):].strip()

#         opened = open_app_dynamic(cleaned)
#         if not opened:
#             opened_site = open_website_dynamic(cleaned)
#             if not opened_site:
#                 speechtx("Could not understand your command")



# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++



# import pyttsx3
# import speech_recognition as sr
# import webbrowser
# import datetime
# import pywhatkit
# import subprocess
# import os
# import shutil
# import pyautogui
# import re
# import time
# import pyjokes

# # ---------------- Voice Functions ----------------
# def sptext():
#     recognizer = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         recognizer.adjust_for_ambient_noise(source)
#         audio = recognizer.listen(source)
#         try:
#             print("Recognizing...")
#             data = recognizer.recognize_google(audio)
#             print("Heard:", data)
#             return data
#         except sr.UnknownValueError:
#             print("Not Understand")
#             return ""

# def speechtx(x):
#     engine = pyttsx3.init()
#     voices = engine.getProperty('voices')
#     if len(voices) > 1:
#         engine.setProperty('voice', voices[1].id)
#     engine.setProperty('rate', 130)
#     engine.say(x)
#     engine.runAndWait()

# # ---------------- YouTube Controls ----------------
# def control_youtube(command):
#     if "pause" in command or "stop youtube" in command:
#         pyautogui.press("k")
#         speechtx("Video paused")
#         return True
#     if "resume" in command or "play youtube" in command:
#         pyautogui.press("k")
#         speechtx("Video resumed")
#         return True
#     match = re.search(r"(forward|backward|rewind)\s+(\d+)(?:\s*(minute|minutes|second|seconds)?)?", command)
#     if match:
#         direction = match.group(1)
#         amount = int(match.group(2))
#         unit = match.group(3) or "seconds"
#         if "min" in unit:
#             amount *= 60
#         steps = amount // 10
#         key = "l" if direction == "forward" else "j"
#         for _ in range(steps):
#             pyautogui.press(key)
#             time.sleep(0.05)
#         speechtx(f"Moved {direction} {amount} seconds")
#         return True
#     return False

# # ---------------- App & Website Functions ----------------
# UWP_APP_IDS = {
#     "whatsapp": "5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
#     "calculator": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
#     "camera": "Microsoft.WindowsCamera_8wekyb3d8bbwe!App",
#     "photos": "Microsoft.Windows.Photos_8wekyb3d8bbwe!App",
#     "mail": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.mail",
#     "calendar": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.calendar",
#     "spotify": "SpotifyAB.SpotifyMusic_zpdnekdrzrea0!Spotify",
#     "edge": "Microsoft.MicrosoftEdge_8wekyb3d8bbwe!MicrosoftEdge"
# }

# KNOWN_EXES = {
#     "whatsapp": ["WhatsApp.exe", "whatsapp.exe", "WhatsAppDesktop.exe"],
#     "chrome": ["chrome.exe"],
#     "firefox": ["firefox.exe"],
#     "vscode": ["Code.exe", "code.exe"],
#     "visual studio code": ["Code.exe", "code.exe"],
#     "notepad": ["notepad.exe"],
#     "vlc": ["vlc.exe"],
#     "spotify": ["Spotify.exe", "spotify.exe"]
# }

# COMMON_SEARCH_DIRS = [
#     os.environ.get("PROGRAMFILES", r"C:\Program Files"),
#     os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"),
#     os.path.expanduser(r"~\AppData\Local"),
#     os.path.expanduser(r"~\AppData\Local\Programs")
# ]

# def open_app_dynamic(raw_name):
#     if not raw_name:
#         return False
#     name = raw_name.lower().strip()
#     for prefix in ("open ", "please ", "launch ", "start "):
#         if name.startswith(prefix):
#             name = name[len(prefix):].strip()
#     appid = UWP_APP_IDS.get(name)
#     if appid:
#         try:
#             subprocess.Popen(["explorer.exe", f"shell:AppsFolder\\{appid}"])
#             speechtx(f"Opening {name}")
#             return True
#         except Exception as e:
#             print("UWP launch failed:", e)
#     path = shutil.which(name) or shutil.which(name + ".exe")
#     if path:
#         try:
#             subprocess.Popen(path)
#             speechtx(f"Opening {name}")
#             return True
#         except Exception as e:
#             print("shutil.which launch failed:", e)
#     return False

# def open_website_dynamic(phrase):
#     site_name = phrase.lower().strip()
#     for prefix in ("open ", "please ", "launch ", "start "):
#         if site_name.startswith(prefix):
#             site_name = site_name[len(prefix):].strip()
#     site_dict = {
#         "google": "https://www.google.com",
#         "google maps": "https://maps.google.com",
#         "gmail": "https://mail.google.com",
#         "youtube": "https://www.youtube.com",
#         "facebook": "https://www.facebook.com",
#         "instagram": "https://www.instagram.com",
#         "linkedin": "https://www.linkedin.com",
#         "twitter": "https://twitter.com",
#         "x": "https://twitter.com",
#         "whatsapp": "https://web.whatsapp.com",
#         "whatsapp web": "https://web.whatsapp.com",
#         "github": "https://github.com",
#         "stackoverflow": "https://stackoverflow.com",
#         "amazon": "https://www.amazon.in",
#         "flipkart": "https://www.flipkart.com",
#         "wikipedia": "https://www.wikipedia.org",
#     }
#     url = site_dict.get(site_name)
#     if not url:
#         guess = site_name.replace(" ", "")
#         if "." not in guess:
#             guess = guess + ".com"
#         url = f"https://{guess}.com"
#     try:
#         webbrowser.open(url)
#         speechtx(f"Opening {site_name}")
#         return True
#     except Exception as e:
#         print("browser open failed:", e)
#         return False

# # ---------------- Spotify Auto-Play Function ----------------
# def play_spotify_web_dynamic(song_name):
#     if not song_name:
#         speechtx("Please tell me the song name")
#         return
#     url = "https://open.spotify.com/search/" + song_name.replace(" ", "%20")
#     webbrowser.open(url)
#     speechtx(f"Searching {song_name} on Spotify")
#     time.sleep(7)  # wait for the page to load
#     try:
#         # Move mouse to first search result and click
#         screen_width, screen_height = pyautogui.size()
#         pyautogui.moveTo(screen_width // 2, int(screen_height * 0.35), duration=0.5)
#         pyautogui.click()
#         speechtx(f"Playing {song_name} now")
#     except Exception as e:
#         print("Error:", e)
#         speechtx("Something went wrong while trying to play the song")

# # ---------------- Main Loop ----------------
# if __name__ == "__main__":
#     speechtx("Assistant is ready")
#     while True:
#         raw = sptext()
#         if not raw:
#             continue
#         cmd = raw.lower().strip()

#         # Basic Q&A
#         if "your name" in cmd:
#             speechtx("My name is Peter")
#             continue
#         if "how old" in cmd or "old are you" in cmd:
#             speechtx("I am three years old")
#             continue
#         if "time" in cmd or "date" in cmd:
#             now = datetime.datetime.now()
#             speechtx(now.strftime("Today is %B %d, %Y and the time is %I:%M %p"))
#             continue

#         # Tell a joke
#         if "joke" in cmd or "make me laugh" in cmd or "tell me something funny" in cmd:
#             joke = pyjokes.get_joke()
#             print("Joke:", joke)
#             speechtx(joke)
#             continue

#         # YouTube controls
#         if any(x in cmd for x in ["pause", "resume", "forward", "backward", "rewind", "stop youtube"]):
#             controlled = control_youtube(cmd)
#             if controlled:
#                 continue

#         # Play YouTube
#         if "play" in cmd and "youtube" in cmd:
#             song = cmd.replace("play", "").replace("on youtube", "").replace("youtube", "").strip()
#             if song:
#                 speechtx(f"Playing {song} on YouTube")
#                 pywhatkit.playonyt(song)
#             else:
#                 speechtx("Please tell me the song name")
#             continue
#         if "youtube" == cmd or cmd.endswith(" youtube"):
#             webbrowser.open("https://www.youtube.com")

#         # Play Spotify dynamically
#         if "play" in cmd and "spotify" in cmd:
#             song = cmd.replace("play", "").replace("on spotify", "").replace("spotify", "").strip()
#             play_spotify_web_dynamic(song)
#             continue

#         # Open Spotify web
#         if "spotify" == cmd or cmd.endswith(" spotify"):
#             webbrowser.open("https://open.spotify.com")
#             speechtx("Opening Spotify")
#             continue

#         # Try apps, else websites
#         cleaned = cmd
#         for p in ("open ", "please open ", "please ", "launch ", "start "):
#             if cleaned.startswith(p):
#                 cleaned = cleaned[len(p):].strip()
#         opened = open_app_dynamic(cleaned)
#         if not opened:
#             opened_site = open_website_dynamic(cleaned)
#             if not opened_site:
#                 speechtx("Could not understand your command")



# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++



import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pywhatkit
import subprocess
import os
import shutil
import pyautogui
import re
import time
import pyjokes

# ---------------- Voice Functions ----------------
def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print("Heard:", data)
            return data
        except sr.UnknownValueError:
            print("Not Understand")
            return ""

def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 130)
    engine.say(x)
    engine.runAndWait()

# ---------------- YouTube Controls ----------------
def control_youtube(command):
    if "pause" in command or "stop youtube" in command:
        pyautogui.press("k")
        speechtx("Video paused")
        return True
    if "resume" in command or "play youtube" in command:
        pyautogui.press("k")
        speechtx("Video resumed")
        return True
    match = re.search(r"(forward|backward|rewind)\s+(\d+)(?:\s*(minute|minutes|second|seconds)?)?", command)
    if match:
        direction = match.group(1)
        amount = int(match.group(2))
        unit = match.group(3) or "seconds"
        if "min" in unit:
            amount *= 60
        steps = amount // 10
        key = "l" if direction == "forward" else "j"
        for _ in range(steps):
            pyautogui.press(key)
            time.sleep(0.05)
        speechtx(f"Moved {direction} {amount} seconds")
        return True
    return False

# ---------------- App & Website Functions ----------------
UWP_APP_IDS = {
    "whatsapp": "5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
    "calculator": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
    "camera": "Microsoft.WindowsCamera_8wekyb3d8bbwe!App",
    "photos": "Microsoft.Windows.Photos_8wekyb3d8bbwe!App",
    "mail": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.mail",
    "calendar": "microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.calendar",
    "spotify": "SpotifyAB.SpotifyMusic_zpdnekdrzrea0!Spotify",
    "edge": "Microsoft.MicrosoftEdge_8wekyb3d8bbwe!MicrosoftEdge"
}

KNOWN_EXES = {
    "whatsapp": ["WhatsApp.exe", "whatsapp.exe", "WhatsAppDesktop.exe"],
    "chrome": ["chrome.exe"],
    "firefox": ["firefox.exe"],
    "vscode": ["Code.exe", "code.exe"],
    "visual studio code": ["Code.exe", "code.exe"],
    "notepad": ["notepad.exe"],
    "vlc": ["vlc.exe"],
    "spotify": ["Spotify.exe", "spotify.exe"]
}

COMMON_SEARCH_DIRS = [
    os.environ.get("PROGRAMFILES", r"C:\Program Files"),
    os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"),
    os.path.expanduser(r"~\AppData\Local"),
    os.path.expanduser(r"~\AppData\Local\Programs")
]

def open_app_dynamic(raw_name):
    if not raw_name:
        return False
    name = raw_name.lower().strip()
    for prefix in ("open ", "please ", "launch ", "start "):
        if name.startswith(prefix):
            name = name[len(prefix):].strip()
    appid = UWP_APP_IDS.get(name)
    if appid:
        try:
            subprocess.Popen(["explorer.exe", f"shell:AppsFolder\\{appid}"])
            speechtx(f"Opening {name}")
            return True
        except Exception as e:
            print("UWP launch failed:", e)
    path = shutil.which(name) or shutil.which(name + ".exe")
    if path:
        try:
            subprocess.Popen(path)
            speechtx(f"Opening {name}")
            return True
        except Exception as e:
            print("shutil.which launch failed:", e)
    return False

def open_website_dynamic(phrase):
    site_name = phrase.lower().strip()
    for prefix in ("open ", "please ", "launch ", "start "):
        if site_name.startswith(prefix):
            site_name = site_name[len(prefix):].strip()
    site_dict = {
        "google": "https://www.google.com",
        "google maps": "https://maps.google.com",
        "gmail": "https://mail.google.com",
        "youtube": "https://www.youtube.com",
        "facebook": "https://www.facebook.com",
        "instagram": "https://www.instagram.com",
        "linkedin": "https://www.linkedin.com",
        "twitter": "https://twitter.com",
        "x": "https://twitter.com",
        "whatsapp": "https://web.whatsapp.com",
        "whatsapp web": "https://web.whatsapp.com",
        "github": "https://github.com",
        "stackoverflow": "https://stackoverflow.com",
        "amazon": "https://www.amazon.in",
        "flipkart": "https://www.flipkart.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    url = site_dict.get(site_name)
    if not url:
        guess = site_name.replace(" ", "")
        if "." not in guess:
            guess = guess + ".com"
        url = f"https://{guess}.com"
    try:
        webbrowser.open(url)
        speechtx(f"Opening {site_name}")
        return True
    except Exception as e:
        print("browser open failed:", e)
        return False

# ---------------- Spotify Auto-Play Function with PNG ----------------
def click_button(image_path, timeout=15):
    start = time.time()
    while time.time() - start < timeout:
        location = pyautogui.locateCenterOnScreen(image_path, confidence=0.8)
        if location:
            pyautogui.click(location)
            return True
        time.sleep(0.5)
    return False

def play_spotify_web_dynamic(song_name):
    if not song_name:
        speechtx("Please tell me the song name")
        return
    url = "https://open.spotify.com/search/" + song_name.replace(" ", "%20")
    webbrowser.open(url)
    speechtx(f"Searching {song_name} on Spotify")
    time.sleep(7)  # wait for the page to load
    if click_button("play_button.png"):
        speechtx(f"Playing {song_name} now")
    else:
        speechtx("Could not find the play button. Make sure the page is visible and the PNG matches.")

def pause_spotify():
    if click_button("pause_button.png"):
        speechtx("Spotify paused")
    else:
        speechtx("Could not find the pause button. Make sure Spotify is visible.")

# ---------------- Main Loop ----------------
if __name__ == "__main__":
    speechtx("Assistant is ready")
    while True:
        raw = sptext()
        if not raw:
            continue
        cmd = raw.lower().strip()

        # Basic Q&A
        if "your name" in cmd:
            speechtx("My name is Peter")
            continue
        if "how old" in cmd or "old are you" in cmd:
            speechtx("I am three years old")
            continue
        if "time" in cmd or "date" in cmd:
            now = datetime.datetime.now()
            speechtx(now.strftime("Today is %B %d, %Y and the time is %I:%M %p"))
            continue

        # Tell a joke
        if "joke" in cmd or "make me laugh" in cmd or "tell me something funny" in cmd:
            joke = pyjokes.get_joke()
            print("Joke:", joke)
            speechtx(joke)
            continue

        # YouTube controls
        if any(x in cmd for x in ["pause", "resume", "forward", "backward", "rewind", "stop youtube"]):
            controlled = control_youtube(cmd)
            if controlled:
                continue

        # Play YouTube
        if "play" in cmd and "youtube" in cmd:
            song = cmd.replace("play", "").replace("on youtube", "").replace("youtube", "").strip()
            if song:
                speechtx(f"Playing {song} on YouTube")
                pywhatkit.playonyt(song)
            else:
                speechtx("Please tell me the song name")
            continue
        if "youtube" == cmd or cmd.endswith(" youtube"):
            webbrowser.open("https://www.youtube.com")

        # Play Spotify dynamically
        if "play" in cmd and "spotify" in cmd:
            song = cmd.replace("play", "").replace("on spotify", "").replace("spotify", "").strip()
            play_spotify_web_dynamic(song)
            continue

        # Pause/Stop Spotify
        if "pause spotify" in cmd or "stop spotify" in cmd:
            pause_spotify()
            continue

        # Open Spotify web
        if "spotify" == cmd or cmd.endswith(" spotify"):
            webbrowser.open("https://open.spotify.com")
            speechtx("Opening Spotify")
            continue

        # Try apps, else websites
        cleaned = cmd
        for p in ("open ", "please open ", "please ", "launch ", "start "):
            if cleaned.startswith(p):
                cleaned = cleaned[len(p):].strip()
        opened = open_app_dynamic(cleaned)
        if not opened:
            opened_site = open_website_dynamic(cleaned)
            if not opened_site:
                speechtx("Could not understand your command")
