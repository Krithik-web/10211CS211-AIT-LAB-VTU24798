# Import required libraries
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize
from nltk import pos_tag

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('omw-1.4')

def get_wordnet_pos(tag):
    if tag.startswith('J'):
        return wordnet.ADJ
    elif tag.startswith('V'):
        return wordnet.VERB
    elif tag.startswith('N'):
        return wordnet.NOUN
    elif tag.startswith('R'):
        return wordnet.ADV
    else:
        return wordnet.NOUN  

lemmatizer = WordNetLemmatizer()

text = "The striped bats are hanging on their feet for best"

tokens = word_tokenize(text)

pos_tags = pos_tag(tokens)

lemmatized_words = [lemmatizer.lemmatize(word, get_wordnet_pos(tag)) for word, tag in pos_tags]

lemmatized_text = ' '.join(lemmatized_words)

print("Original Text:")
print(text)
print("\nLemmatized Text:")
print(lemmatized_text)
