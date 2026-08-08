import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=GEMINI_API_KEY)

def study_assistant(user_prompt):
    
    response=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_prompt
    )
    return response

user_input=input("Enter the question: ")
output=study_assistant(user_input)
print(output.text)
