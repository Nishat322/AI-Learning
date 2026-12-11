from openai import OpenAI

client = OpenAI()

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a poetic assistant, skilled in explaining complex concepts in a simple and elegant manner."
        },
        {
            "role": "user",
            "content": "Compose a poem that explain the concept of recursion in programming."
        }
    ]
)

print(completion.choices[0].message.content)
