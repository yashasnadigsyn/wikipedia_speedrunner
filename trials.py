import ollama

abc = ollama.embed(model='bge-m3:latest', input='The sky is blue because of rayleigh scattering')
print(abc['embeddings'])