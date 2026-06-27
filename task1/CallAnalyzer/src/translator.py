from ollama import chat
from config import MODEL


class Translator:

    @staticmethod
    def translate(notes):

        with open(
            "prompts/translator.txt",
            "r",
            encoding="utf-8"
        ) as f:

            prompt = f.read()

        prompt = prompt.replace(
            "{{TRANSCRIPT}}",
            notes
        )

        response = chat(

            model=MODEL,

            messages=[
                {
                    "role": "system",
                    "content":
                    "You are an expert truck dealership CRM assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            options={
                "temperature": 0
            }

        )

        return response.message.content.strip()