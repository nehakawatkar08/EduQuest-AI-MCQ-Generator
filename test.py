from transformers import pipeline

qg = pipeline(
    "text2text-generation",
    model="./t5-base-qg-hl",
    tokenizer="./t5-base-qg-hl"
)

text = (
    "Java was developed by "
    "<hl>James Gosling<hl> "
    "at Sun Microsystems."
)

result = qg(
    text,
    max_length=64
)

print(result[0]["generated_text"])