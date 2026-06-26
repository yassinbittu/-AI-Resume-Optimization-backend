from groq import Groq
import google.generativeai as genai

from app.config import (
    AI_PROVIDER,
    GROQ_API_KEY,
    GEMINI_API_KEY,
)

def generate_response(prompt: str):

    print("Using Provider:", AI_PROVIDER)

    if AI_PROVIDER == "groq":

        client = Groq(
            api_key=GROQ_API_KEY
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        )

        return response.choices[0].message.content

    elif AI_PROVIDER == "gemini":

        genai.configure(
            api_key=GEMINI_API_KEY
        )

        model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

        response = model.generate_content(
            prompt
        )

        return response.text

    else:
        raise Exception(
            f"Unsupported provider: {AI_PROVIDER}"
        )