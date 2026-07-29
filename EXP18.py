from transformers import BertTokenizer, BertModel
import torch

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
model = BertModel.from_pretrained("bert-base-uncased")

s1 = "The cat sat on the mat."
s2 = "A cat is sitting on the mat."

input1 = tokenizer(s1, return_tensors="pt")
input2 = tokenizer(s2, return_tensors="pt")

emb1 = model(**input1).last_hidden_state.mean(dim=1)
emb2 = model(**input2).last_hidden_state.mean(dim=1)

cosine = torch.nn.functional.cosine_similarity(emb1, emb2)

print("Cosine Similarity:", cosine.item())
