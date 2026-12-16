# This script allows you to interact with the AI agent and get answers to your questions.
import os
import requests
from dotenv import load_dotenv
import time

start = time.time()

load_dotenv()

CHAT_URL = os.getenv("SERVER_URL")
MODEL = os.getenv("MODEL")


messages = [
    
    {
        "role": "system", 
        "content": "You are a helpful AI assistant. Provide short and clear answers."
     },
]

print ("\n🤖 AGENT IS WORKING 🤖\n")

while True:
    userInput = input("Your Prompt: ").strip()

    if not userInput:
        continue
    if userInput.lower() == "exit":
        break

    messages.append({'role': "user", 'content': userInput})

    payload = {
        'model': MODEL,
        'messages': messages,
        'think': True,
        "options": {
                "num_predict": 600,   
                "temperature": 0.2 
            },
        'stream': False,
    
    }

    try:
        print(f'\n🤖 AI IS THINKING Please Wait....🤖')
        response = requests.post(CHAT_URL, json=payload, timeout=600)
        response.raise_for_status()
        data = response.json()
        
        assistent_reply = data['message']['content']

        print(f'\n🤖 AI Reply: {assistent_reply}\n \n')
        messages.append({"role": "assistent", "content": assistent_reply})
    except:
        print("\n🤖 Sorry AI can't handle your request right now please try again later....\n")