import speech_recognotion as sr
import pyttsx3 
from googletrans import translator
def speak(text, language="em"):
    engine =pyttsx3.init()
    engine.setProperty("rate",150)
    voice = engine.getProperty('voices')
    if language == "en":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voices',voices[1].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("???? please speak now in English...")
        audio= Recognizer.listen(source)
    try:
        print("???? Recognizing speech...")
        text=recognizer.recognize_goolge(audio, language="EN-US")
        print(f"you said:{text}")
        return text
    except sr.UnknownValueError:
        print("could not understand the audio")
    except sr.RequestError as e:
        print(" API Error:{e}")
    return ""
def translate_text(text,target_language="es"):
    Spanish (es)
    translator =translator()
    translation=translator.translate(text, dest=target_language)
    print(f"???? translated text:{translation.text}")
    retrun translation.text
def display_language_options():
    print("???? Available translation languages:")
    print("1.arabic(ar)")
    print("2.urdu(ur)")
    print("3.spanish(es)")
    print("4.maldova(md)")
    print("5.japnesse(jp)")
    print("6.italyan(it)")
    print("7.korean(kr)")
    print("8.chinese(ch)")
    choice=input("please select the target lauguage number(1-8)")
    language_dict={
        "1": "ar",
        "2":"ur",
        "3": "es",
        "4":"md",
        "5":"jp",
        "6":"it",
        "7":"kr",
        "8":"ch"   
}
return language_dict.get(choice,"es")
def main():
    target_language=display_language_options()
    original+text=speech_to_text()
    if original_text:
        translated_text=translate_text(original_text, target_language=target_lauguage)
        speak(translated_text, language="en")
        print("translation spoken out!")
    if __name__ =="__main__":
        main()