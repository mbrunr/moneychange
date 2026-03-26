from typing import Tuple, Dict
import dotenv
import os
import json
import requests
import streamlit as st
from langdetect import detect, LangDetectException
import datetime

from dotenv import load_dotenv



load_dotenv()
EXCHANGERATE_API_KEY = os.getenv('EXCHANGERATE_API_KEY')

print (EXCHANGERATE_API_KEY)



# Risposte minime per varie lingue
responses = {
    "it": {
        "empty": "Per favore, inserisci una domanda.",
        "come stai": "Sto bene, grazie!",
        "che ore sono": lambda: f"Sono le {datetime.datetime.now().hour}:{datetime.datetime.now().minute:02d}",
        "default": "Non so rispondere a questa domanda."
    },
    "en": {
        "empty": "Please enter a question.",
        "how are you": "I'm fine, thank you!",
        "what time is it": lambda: f"The time is {datetime.datetime.now().hour}:{datetime.datetime.now().minute:02d}",
        "default": "I don't know how to answer this question."
    },
    "es": {
        "empty": "Por favor, ingresa una pregunta.",
        "cómo estás": "¡Estoy bien, gracias!",
        "qué hora es": lambda: f"Son las {datetime.datetime.now().hour}:{datetime.datetime.now().minute:02d}",
        "default": "No sé cómo responder a esta pregunta."
    },
    "fr": {
        "empty": "Veuillez entrer une question.",
        "comment ça va": "Je vais bien, merci!",
        "quelle heure est-il": lambda: f"Il est {datetime.datetime.now().hour}h{datetime.datetime.now().minute:02d}",
        "default": "Je ne sais pas comment répondre à cette question."
    },
    "de": {
        "empty": "Bitte geben Sie eine Frage ein.",
        "wie geht es dir": "Mir geht es gut, danke!",
        "wie spät ist es": lambda: f"Es ist {datetime.datetime.now().hour}:{datetime.datetime.now().minute:02d} Uhr",
        "default": "Ich weiß nicht, wie ich diese Frage beantworten soll."
    }
}

st.title("Domanda e Risposta Multilingue")

question = st.text_input("Inserisci la tua domanda / Enter your question:")

if st.button("Submit"):
    question_stripped = question.strip()
    if question_stripped == "":
        # Default a italiano se vuoto
        st.info(responses["it"]["empty"])
    else:
        try:
            lang = detect(question_stripped)
        except LangDetectException:
            lang = "it"

        if lang not in responses:
            # fallback se lingua non supportata
            lang = "en"

        q_lower = question_stripped.lower()

        # Matching semplice per frase chiave in ogni lingua
        if lang == "it":
            if "come stai" in q_lower:
                answer = responses[lang]["come stai"]
            elif "che ore sono" in q_lower:
                answer = responses[lang]["che ore sono"]()
            else:
                answer = responses[lang]["default"]

        elif lang == "en":
            if "how are you" in q_lower:
                answer = responses[lang]["how are you"]
            elif "what time is it" in q_lower:
                answer = responses[lang]["what time is it"]()
            else:
                answer = responses[lang]["default"]

        elif lang == "es":
            if "cómo estás" in q_lower:
                answer = responses[lang]["cómo estás"]
            elif "qué hora es" in q_lower:
                answer = responses[lang]["qué hora es"]()
            else:
                answer = responses[lang]["default"]

        elif lang == "fr":
            if "comment ça va" in q_lower:
                answer = responses[lang]["comment ça va"]
            elif "quelle heure est-il" in q_lower:
                answer = responses[lang]["quelle heure est-il"]()
            else:
                answer = responses[lang]["default"]

        elif lang == "de":
            if "wie geht es dir" in q_lower:
                answer = responses[lang]["wie geht es dir"]
            elif "wie spät ist es" in q_lower:
                answer = responses[lang]["wie spät ist es"]()
            else:
                answer = responses[lang]["default"]

        else:
            answer = responses["en"]["default"]

        st.success(answer)

def get_exchange_rate(base: str, target: str, amount: str) -> Tuple:
    """Return a tuple of (base, target, amount, conversion_result (2 decimal places))"""
    url = f"https://v6.exchangerate-api.com/v6/{EXCHANGERATE_API_KEY}/pair/{base}/{target}/{amount}"

    
    
    #print (requests.get(url).text)
    #return (base,target,amount,EXgCHANGERATE_API_KEY)
    response = json.loads(requests.get(url).text)
    return (base, target, amount, f'{response["conversion_result"]:.2f}')


print(get_exchange_rate("USD","EUR","100"))

def call_llm(textbox_input) -> Dict:
    """Make a call to the LLM with the textbox_input as the prompt.
       The output from the LLM should be a JSON (dict) with the base, amount and target"""
    try:
        completion = ...
    except Exception as e:
        print(f"Exception {e} for {text}")
    else:
        return completion

def run_pipeline():
    """Based on textbox_input, determine if you need to use the tools (function calling) for the LLM.
    Call get_exchange_rate(...) if necessary"""

    if True: #tool_calls
        # Update this
        st.write(f'{base} {amount} is {target} {exchange_response["conversion_result"]:.2f}')

    elif True: #tools not used
        # Update this
        st.write(f"(Function calling not used) and response from the model")
    else:
        st.write("NotImplemented")