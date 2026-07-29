from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

prompts = [
    "Artificial Intelligence",
    "The future of healthcare",
    "Python programming"
]

for prompt in prompts:
    print("Prompt:", prompt)

    response = generator(prompt, max_length=50, num_return_sequences=1)

    print(response[0]["generated_text"])
    print("-" * 50)
