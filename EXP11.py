from transformers import BertTokenizer

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

sentence = "Machine learning is transforming the world."

print(tokenizer.tokenize(sentence))
