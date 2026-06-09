import os
import random
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client= Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation_history= []

SYSTEM_PROMPT= """ You are a helpful and friendly chatbot assistant.
You remember the conversation history and use it to provide contextually clear, concise and relevant responses.
Keep responses short - 2 or 3 sentences unless the user asks for more details."""

def get_response(user_input):
    conversation_history.append({
        "role": "user",
        "content": user_input
            })
    

    response = client.chat.completions.create(
        model= "llama-3.3-70b-versatile",
        messages= [
           {"role": "system","content": SYSTEM_PROMPT },
           *conversation_history
           ],

        max_tokens= 1049,
        temperature=0.7
    )

    reply= response.choices[0].message.content

    conversation_history.append({
         "role": "assistant",
         "content": reply
     })
    return reply 

def main():
  print("Chatbot ready! Type 'quit' to exit.\n")
  while True:
    user_input = input("You: ")
    if not user_input:
        continue
    if user_input.lower() in ['quit','bye','goodbye','exit']:
        print("Chatbot: Goodbye! Have a great day!")
        break
    response = get_response(user_input)
    print(f"Chatbot: {response}\n")  

if __name__ == "__main__":
    main()

 