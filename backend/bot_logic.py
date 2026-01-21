import openai

openai.api_key = "sk-739811082yjbeqpgkcijdtm"

def qualify_lead(text):
    prompt = f"""Extract name, budget, intent, urgency and language from: "{text}". Return as JSON."""
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "system", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]