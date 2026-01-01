from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt', quiet=True)

text = "Don't stop believing! It's amazing."

print("split():", text.split())
print("word_tokenize():", word_tokenize(text))
