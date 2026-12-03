from client import client, MODEL  # client.py connects to the provider named in .env

response = client.chat.completions.create(  # send one request to the model
    model=MODEL,
    messages=[{"role": "user", "content": "In one sentence, what does a college help desk do?"}],
)
print(response.choices[0].message.content)  # print only the reply text
