from ollama import chat
from config import MODEL

def analyze(notes, prompt):

    prompt = prompt.replace(
        "{{TRANSCRIPT}}",
        notes
    )

    response = chat(
        model=MODEL,
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        format="json",
        options={
            "temperature":0
        }
    )

    return response.message.content