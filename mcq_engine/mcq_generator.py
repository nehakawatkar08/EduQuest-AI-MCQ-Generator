from transformers import pipeline

qg_pipeline = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)