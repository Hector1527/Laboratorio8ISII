import datetime
from config import FEATURE_FLAGS

def log(msg):
    if FEATURE_FLAGS["LOGGING"]:
        print(f"[{datetime.datetime.now()}] LOG: {msg}")

def get_greeting(name):
    if FEATURE_FLAGS["MULTI_LANGUAGE"]:
        lang = input("Idioma (es/en/fr): ").strip()
        greetings = {"es": "Hola", "en": "Hello", "fr": "Bonjour"}
        return f"{greetings.get(lang, 'Hola')}, {name}!"
    return f"Hola, {name}!"

def main():
    log("Aplicación iniciada")
    
    if FEATURE_FLAGS["USER_INPUT"]:
        name = input("Ingresa tu nombre: ")
    else:
        name = "Mundo"
    
    print(get_greeting(name))
    log("Aplicación finalizada")

if __name__ == "__main__":
    main()
