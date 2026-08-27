from fastapi import FastAPI, HTTPException
from groq import Groq

app = FastAPI()

GROQ_KEYS = [
    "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",
    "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",
    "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",
    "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",
    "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",
    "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",
    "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",
    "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"
]

current_key_index = 0

def get_next_groq_client():
    global current_key_index
    key = GROQ_KEYS[current_key_index]
    current_key_index = (current_key_index + 1) % len(GROQ_KEYS)
    return Groq(api_key=key)

@app.post("/generate")
def generate_ai_response(prompt: str):
    try:
        client = get_next_groq_client()
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1024
        )
        return {"status": "success", "response": completion.choices[0].message.content}
    except Exception as e:
        try:
            client = get_next_groq_client()
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1024
            )
            return {"status": "success", "response": completion.choices[0].message.content}
        except Exception as err:
            raise HTTPException(status_code=500, detail=f"خطأ: {str(err)}")
