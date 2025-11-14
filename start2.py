import ollama

# response = ollama.list()

# print(response)

# res = ollama.chat(
#     model="llama3.2",
#     messages=[
#         {"role": "user", "content": "Tell me a story and make it funny."},
#     ] 
# )

# res = ollama.chat(
#     model="llama3.2",
#     messages=[
#         {"role": "user", "content": "Why is the sky blue?"},
#     ],
#     stream=True
# )

# for chunk in res:
#     print(chunk["message"]["content"], end="", flush=True)


res = ollama.generate(
    model="llama3.2",
    prompt="Tell me a story and make it funny.",
)

#show
print(ollama.show("llama3.2"))