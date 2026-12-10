from openai import OpenAI

client = OpenAI()

user_prompt = input("Masukkan pertanyaan atau perintah kamu: ")

for temp in [0.2, 1.0]:
    print(f"\n=== Hasil dengan Temperature {temp} ===")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Kamu adalah asisten yang menjawab dengan singkat, jelas, dan informatif."},
            {"role": "user", "content": user_prompt}
        ],
        temperature=temp,
        max_tokens=150
    )
print(response.choices[0].message.content)
