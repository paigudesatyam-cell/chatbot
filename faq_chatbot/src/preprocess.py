import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Force necessary NLTK components
nltk.download('punkt', force=True)
nltk.download('punkt_tab', force=True)
nltk.download('stopwords', force=True)
nltk.download('wordnet', force=True)

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Dictionary to handle short forms and acronyms automatically
SHORTHAND_MAP = {
    "ai": "artificial intelligence",
    "ml": "machine learning",
    "dl": "deep learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "genai": "generative artificial intelligence",
    "llm": "large language model",
    "ann": "artificial neural network"
}

def clean_and_tokenize(text):
    if not text:
        return ""
        
    # 1. Force lowercase to handle case insensitivity completely
    text = str(text).lower().strip()
    
    # 2. Expand shortcuts / abbreviations
    words = text.split()
    expanded_words = [SHORTHAND_MAP.get(w, w) for w in words]
    text = " ".join(expanded_words)
    
    # 3. Tokenize text into words
    tokens = word_tokenize(text)
    
    # 4. Strip punctuation and drop tiny grammatical stop words
    cleaned_tokens = []
    for token in tokens:
        token = token.translate(str.maketrans('', '', string.punctuation))
        if token and token not in stop_words:
            # Lemmatize (e.g., converting 'running' to 'run', 'explained' to 'explain')
            cleaned_tokens.append(lemmatizer.lemmatize(token))
            
    return " ".join(cleaned_tokens)