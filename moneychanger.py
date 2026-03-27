from typing import Tuple, Dict
import dotenv
import os
import json
import requests
import streamlit as st
from langdetect import detect, LangDetectException
import datetime
from langsmith import wrappers, traceable

from dotenv import load_dotenv

from openai import OpenAI

token = os.environ["GITHUB_TOKEN"]
#endpoint = "https://models.inference.ai.azure.com"
#model_name = "openai/o4-mini"

endpoint = "https://models.github.ai/inference"
model_name = "openai/gpt-4o"


client = OpenAI(
    base_url=endpoint,
    api_key=token,
)

load_dotenv()
EXCHANGERATE_API_KEY = os.getenv('EXCHANGERATE_API_KEY')

print (EXCHANGERATE_API_KEY)
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = "moneychanger"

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

    tools = [
        {
            "type": "function",
            "function": {   # 👈 QUESTO mancava
                "name": "get_exchange_rate",
                "description": "Get the exchange rate for two currencies.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "base": {
                            "type": "string",
                            "description": "The base currency code.",
                        },
                        "target": {
                            "type": "string",
                            "description": "The target currency code.",
                        },
                        "amount": {
                            "type": "string",
                            "description": "The amount of the base currency.",
                        }
                    },
                    "required": ["base", "target", "amount"],
                },
            }
        }
    ]
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "developer",
                    "content": "You are a helpful assistant.",
                },
                {
                    "role": "user",
                    "content": textbox_input,
                }
            ],
            temperature=1.0,
            top_p=1.0,
            max_tokens=1000,
            model=model_name,
            tools=tools,
            )

        print(response.choices[0].message.content)

    except Exception as e:
        #print(f"Exception {e} for {text}")
        print(f"Exception {e} for {textbox_input}")

    else:
        return response

def run_pipeline(user_input):
    response = call_llm(user_input)

    if not response:
        return

    message = response.choices[0].message

    # Caso 1: risposta normale
    if message.content:
        st.write("💬 Risposta LLM:")
        st.write(message.content)

    # Caso 2: tool call
    if message.tool_calls:
        tool_call = message.tool_calls[0]
        args = json.loads(tool_call.function.arguments)

        result = get_exchange_rate(
            args["base"],
            args["target"],
            args["amount"]
        )

        st.write("💱 Exchange rate reale:")
        st.write(result)
    


## Title of  the app
st.title("Domanda e Risposta Multilingue")

# Text box for user input
user_input = st.text_input("Enter the amount and the currency")
# Submit button
if st.button("Submit"):
    # Display the input text below the text box
    run_pipeline(user_input)