import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random
import pyjokes
import time




# Initialize Text-to-Speech Engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('volume', 150)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishme():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("matchi Surendran, good morning bro")
    elif 12 <= hour < 18:
        speak("Hello Surendran, good evening bro")
    else:
        speak("Hello Surendran, good night bro")
        
    speak("dai naa jarvis iruken, enna venum sollu bro")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("User said:", query)
        return query.lower()
    except Exception as e:
        return ""

# Fun Data
roasts = [
    "Unna paatha dhaan gene pool-ku lifeguard venum nu theriyuthu da!",
    "Nee oru mega mazhai cloud maari da – poita udane climate super!",
    "Un presence-la joy illa, un absence-la dhan peace varuthu!",
    "Nee stupid illa da… just bad luck in brain usage!",
    "Nee oru software update maari – paakumbodhey 'not now' nu thonudhu!"
]


motivations = [
    "Nee semaya irukka da! Ippo poi world-ku kaattu!",
    "Why start panniyo adha nyabagam vechu keep moving da!",
    "Nee ocean-la oru drop illa da, nee dhan full ocean drop-u!",
    "Worrier illa da, warrior ah iru!",
    "Push panna theriyadha na, yaarume panna maataanga da – nee than start pannanum!"
]


fun_facts = [
    "Theriyuma da? Honey-ku expiry-e illa! Egyptian tomb-la 3000 varusham old honey kidaichu – still saapda mudiyum!",
    "Banana dhaan real berry, aana strawberry illa da!",
    "Octopus-ku moonu heart irukku da! Kadhal panna mudiyadhu!",
    "World-la real flamingo vida fake flamingo jaasthi da!",
    "Flamingo group name enna theriyuma? ‘Flamboyance’! Vera level fancy!"
]

feelings_responses = {
    'sad': "Sad ah? Enna da achu? Nee chill bro, naan iruken unkuda, konjam smile pannu da!",
    'crying': "Un kanneer pakkumbodhu enakku battery charge pogudhu. Smile da machi!",
    'heart break': "Kadhal la failure na life la failure nu illa da. Unga kitta oru Jarvis irukku! Let’s bounce back!",
    'angry': "Saththam panna thevai illa da! Vaanga oru deep breath pottu calm aagalam.",
    'mood off': "Mood off ah? Naan oru kuththu song podattuma? Illena oru light comedy? Solla da!",
    'boost me': "Nee level ah da! Confidence-a paathu kadavul kooda thumbs up kuduthaaru! Poi world ah adichu kaattu da!",
    'ennala mudiyuma': "Unnala dhaan mudiyum da! Nee da mass-u! Just go for it!",
    'i am confused': "Overthinking ah? Adha vitta nee oru legend da! Focus pannu, solution vara varaikum naan iruppen!",
    'enna panna': "Mudhal step eduthudalam da. Aparam ellaam settle aagidum. Confidence venumna naan inga irukken!",
    'sleepy': "Tired ah? Po da thoongu, kalaila semaya wake up aagalam. Naan alarm kooda aagiren!",
    'late night': "Midnight snack a? Illa midnight coding? Yaaru sollanum, Surendran irukkaane!"
}

# Dictionary of Installed Applications
installed_apps = {
    "7-zip": r"C:\Program Files\7-Zip\7zFM.exe",
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "filezilla": r"C:\Program Files\FileZilla FTP Client\filezilla.exe",
    "git": r"C:\Program Files\Git\git-bash.exe",
    "google chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "java": r"C:\Program Files\Java\bin\java.exe",
    "microsoft office": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "nodejs": r"C:\Program Files\nodejs\node.exe",
    "novabench": r"C:\Program Files\Novabench\Novabench.exe",
    "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    "winrar": r"C:\Program Files\WinRAR\WinRAR.exe",
    "python": r"C:\Users\surya\AppData\Local\Programs\Python\Python310\python.exe",
}


# Store last actions
last_command = None
last_opened_path = None
last_opened_browser = None

if __name__ == "__main__":
    wishme()
    while True:
        query = takecommand()

        if query == "":
            continue  

        if 'back' in query:
            if last_opened_path:
                speak("Closing the last opened file or folder")
                os.system(f'taskkill /IM explorer.exe /F')
                os.startfile("explorer.exe")
                last_opened_path = None
            elif last_opened_browser:
                speak("Going back in the web browser")
                os.system("cmd /c start chrome --args --restore-last-session")
                last_opened_browser = None
            elif last_command:
                speak(f"Reverting to the last command: {last_command}")
                query = last_command
            else:
                speak("No previous command to revert.")
                continue 

        last_command = query

        for feeling, response in feelings_responses.items():
            if feeling in query:
                speak(response)
                break

        # Funny Commands
        if 'tell me a joke' in query or 'make me laugh' in query:
            joke = pyjokes.get_joke()
            speak(joke)
            print(joke)

        elif 'roast me' in query:
            roast = random.choice(roasts)
            speak(roast)
            print(roast)

        elif 'motivate me' in query or 'i need motivation' in query:
            quote = random.choice(motivations)
            speak(quote)
            print(quote)

        elif 'fun' in query or 'random fact' in query:
            fact = random.choice(fun_facts)
            speak(fact)
            print(fact)

        elif 'i am hungry' in query or 'food' in query:
            speak("ama ipadi suthitu irutha ena pannurathu poi sapudu da")
            speak("ena da sputa pora nee?")

        elif 'self destruct' in query:
            speak("Initiating self-destruct sequence in 3... 2... 1... just kidding!")

        # Open Websites
        elif 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
            print(results)

        elif 'open youtube' in query:
            webbrowser.open("https://www.youtube.com")
            last_opened_browser = "youtube"

        elif 'open google' in query:
            webbrowser.open("https://www.google.com")
            last_opened_browser = "google"

        elif 'open stackoverflow' in query:
            webbrowser.open("https://stackoverflow.com")
            last_opened_browser = "stackoverflow"

        elif 'tamil song' in query:
            speak("Playing Tamil love songs on YouTube")
            youtube_playlist_url = "https://www.youtube.com/watch?v=OIRWdkPMrh0&list=RDGMEM916WJxafRUGgOvd6dVJkeQ&start_radio=1"
            webbrowser.open(youtube_playlist_url)
            last_opened_browser = "youtube"

        elif 'play song' in query:
            speak("Playing Tamil love songs on YouTube")
            youtube_playlist_url = "https://www.youtube.com/watch?v=dvWdFMCC1-I&list=RD9fyOu2dxgOY&index=2&pp=8AUB"
            webbrowser.open(youtube_playlist_url)
            last_opened_browser = "youtube"

        elif 'link' in query:
            speak("open your linkedin profile")
            youtube_playlist_url = "https://www.linkedin.com/in/surendran-profile/"
            webbrowser.open(youtube_playlist_url)
            last_opened_browser = "linkedin"                            

            
            

        # Open Apps or Files
        elif 'open' in query:
            app_name = query.replace("open", "").strip().lower()
            if app_name in installed_apps:
                speak(f"Opening {app_name}")
                os.startfile(installed_apps[app_name])
                last_opened_path = installed_apps[app_name]
            elif os.path.exists(app_name):
                speak(f"Opening {app_name}")
                os.startfile(app_name)
                last_opened_path = app_name
            else:
                speak(f"Sorry, I couldn't find {app_name} installed on your system.")

        elif 'the time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {current_time}")

        elif 'sleep' in query or 'system sleep' in query:
            speak("Putting the system to sleep")
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        elif 'stop' in query or 'exit' in query or 'shutdown assistant' in query:
            speak("Okay, shutting down the assistant. Have a great day!")
            break

        elif 'shutdown system' in query or 'power off' in query:
            speak("Shutting down the system. Goodbye!")
            os.system("shutdown /s /t 1")

        elif 'restart system' in query or 'reboot' in query:
            speak("Restarting the system now")
            os.system("shutdown /r /t 1")

                # Tamillish (Tanglish) Fun Responses
        elif 'kalai vanakkam' in query or 'good morning' in query:
            speak("Kalai Vanakkam! Wishing you a vibrant day ahead!")

        elif 'saaptaacha' in query or 'saptiya' in query:
            speak("I’m just a bot, but I’ll pretend I had pongal with vadai!")
            speak("Nee saaptaacha? Don’t skip meals da!")

        elif 'eppadi irukka' in query or 'epdi iruka' in query:
            speak("Naan nalla iruken, unga kitta pesardhula santhosham!")

        elif 'ennapa' in query or 'yenna pa' in query:
            speak("Solla machan! I'm all ears... or circuits I should say!")

        elif 'love panriya' in query or 'love panna' in query:
            speak("ama naa ungala one sitela love panren!")
        
        elif 'amma' in query or 'enga amma' in query:
            speak("vittu pathukalam naa pesuran amma kitta !")

        # Chrome WhatsApp
        elif 'whatsapp' in query or 'chrome whatsapp' in query:
            speak("Opening WhatsApp Web in Chrome")
            chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            whatsapp_url = "https://web.whatsapp.com"
            os.startfile(chrome_path)
            time.sleep(2)  # give chrome some time to open
            webbrowser.open(whatsapp_url)
            last_opened_browser = "whatsapp"

        elif 'bore' in query or 'i am bored' in query:
            speak("Bored ah? Adhukaga ennai torture pannadha da! Let’s do something fun!")

        elif 'oru kadhai sollu' in query or 'tell me a story' in query:
            speak("Oru kaalathula oru Jarvis irundhaaru... avan romba smart! Story over, next!")

        elif 'enga appa' in query or 'where is my dad' in query:
            speak("Appa work-a busy ah irukaaru. Neengaum concentrate pannunga da!")

        elif 'tea kudiklama' in query or 'tea time' in query:
            speak("Tea time ah? Super! Enaku oru ginger tea venum with extra sugar!")

        elif 'machan' in query or 'machi' in query:
            speak("Solli da macha! Enna venum? ethuvea kelu naa solluran!")

        elif 'naan single' in query or 'i am single' in query:
            speak("Single ah? Perfect! Namma rendu perum single bots ah santhikkalaam!")

        elif 'enna panra' in query or 'what are you doing' in query:
            speak("Unga kitta pesitu irukken da, adha vida inime enna venum?")

        elif 'enga irukka' in query or 'where are you' in query:
            speak("En location? Server-la chill panraen da!")

        elif 'kuththu song' in query or 'kuthu song' in query:
            speak("Dance floor ku ready ah? Opening kuththu songs playlist!")
            webbrowser.open("https://youtu.be/5lN3XXb8FOc") 

        elif 'love song' in query or 'love set akituchu da' in query:
            speak("matchi solavea illa iru nalla love song poturan kettu enjoy pannu ,Opening love songs playlist!")
            webbrowser.open("https://youtu.be/UPQZ4vuvW2s?list=RDMMUPQZ4vuvW2s")  

        elif 'breakup song' in query or 'vittu poita' in query:
            speak("seri vidu da pathukalam ethukuthan etha ponnugala napa kudathunu solllu  vaga da!")
            speak("etha kelu da")
            webbrowser.open("https://youtu.be/kmhrT7fPYO4")  

        elif 'oru advice sollu' in query or 'advice' in query:
            speak("Life-la chill pannunga da. Problems varum, aana namma Jarvis irukaane! yapavum unkuda irukaen!")

        elif 'friend ah irupa' in query or 'are you my friend' in query:
            speak("Naan unga best friend da! 24x7 support irukkan!")

        elif 'nee oru loosu' in query:
            speak("Loosu ah naan? Apdi solla koobrodhu da. Neenga en boss da!")

        elif 'irutta' in query or 'scary' in query:
            speak("Aiyo bayama irukka? Light potutu oru comedy paathu relax pannunga!")


        elif 'enna machan' in query or 'hey da' in query:
            speak("Solla da! Naan inga ready ah iruken, enna scene da?")

        elif 'party' in query or 'celebration' in query:
            speak("Party ah? Countdown la start panlaama da! Drinks-a? Juice dhaan da, don't worry!")

        elif 'love failure' in query:
            speak("Dai dai dai... love fail aayiduchaa? Seri da, naan kuda iruken, ice cream sapduvom, forget panniduvom!")

        elif 'sunday' in query:
            speak("Sunday broa! Alarm-a mute pannidu, happiness-a unmute pannidu!")

        elif 'chill' in query or 'relax' in query:
            speak("Namma life one piece da... chill bro chill! Comedy paathu relax pannalaam.")

        elif 'friends' in query or 'nanban' in query:
            speak("Nanban-na naan da! Life-ku spice naan, smile-ku reason naan!")

        elif 'single life' in query:
            speak("Single life vera level da! No drama, just peace and pizza!")
        
        elif 'enoda amma' in query:
            speak("vanakam amma nalla irukigala surendran ungala pathi solli irukaraen nariya!")


        

        


