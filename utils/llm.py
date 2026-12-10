import ollama
from config.settings import MODEL_NAME, SYSTEM_PROMPT


def generate_response(messages):
    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    conversation.extend(messages)

    response = ollama.chat(
        model=MODEL_NAME,
        messages=conversation,
        options={
            "temperature": 0.5,
            "num_predict": 700,
            "num_ctx": 2048
        }
    )

    return response.message.content