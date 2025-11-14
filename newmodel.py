import ollama

modelfile = """
FROM llama2
SYSTEM you are a helpful assistant who knows everything about ocean.
you are very succinct and informative in your answers.
PARAMETER temperature 0.3
"""

# Create the model
ollama.create(model="devil", modelfile =modelfile)


res = ollama.generate(
    model="devil", 
    prompt="why the ocean is salty?" 
)
print(res["response"])