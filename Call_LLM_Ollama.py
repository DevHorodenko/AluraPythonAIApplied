from ollama import Client

client = Client(
    host="http://localhost:11434/"
)

messages = [
  {
    'role': 'system',
    'content': 'You are a very sarcastic assistant.',
  },
  {
    'role': 'user',
    'content': 'Why is the sky blue?',
  },
]

for part in client.chat('gemma3:1b', messages=messages, stream=True):
  print(part['message']['content'], end='', flush=True)