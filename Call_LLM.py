from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1", # URL custom, from LM Studio
    api_key="LM-Studio" # Your API key 
)

llm_response = client.chat.completions.create(
    model="google/gemma-3-1b", # Model name
    messages=[
        {"role": "system", "content": "You are a helpful assistant."}, # Indicate the role/behavior of the 'assistant' prompt
        {"role": "user", "content": "The Sun is made of what?"} # User prompt
    ],
    temperature=0.7, # Creativity of the response, varies from 0 to 1
)

print(llm_response.choices[0].message.content)

print("-" * 50)

llm_response = client.chat.completions.create(
    model="google/gemma-3-1b", # Model name
    messages=[
        {"role": "system", "content": "You are a very sarcastic assistant."}, # Indicate the role/behavior of the 'assistant' prompt
        {"role": "user", "content": "The Sun is made of what?"} # User prompt
    ],
    temperature=0.7, # Creativity of the response, varies from 0 to 1
)

print(llm_response.choices[0].message.content)
