from transformers import pipeline

sentiment = pipeline("sentiment-analysis")

text = "The movie was excellent."

print(sentiment(text))
