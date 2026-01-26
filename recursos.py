import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import pandas as pd

# Limpieza del texto
nltk.download('punkt') # Tokenizar (separar palabras)
nltk.download('punkt_tab')
nltk.download('stopwords') # Quitar palabras vacías (funcionales)
nltk.download('wordnet') # Lematización (raíces de palabras)

def limpiar_texto(texto):
    # Convertir el texto a minúsculas
    texto = texto.lower()
    
    # Convertir el string en una lista de palabras
    palabras = word_tokenize(texto.lower())
    
    # Eliminar puntuación y caracteres especiales
    palabras = [p for p in palabras if p.isalnum()]
    
    # Eliminar stopwords (palabras funcionales)
    stop_words = set(stopwords.words('spanish'))
    palabras = [p for p in palabras if p not in stop_words]
    
    # Reducir palabras a su raíz (lematización)
    lemmatizer = WordNetLemmatizer()
    palabras = [lemmatizer.lemmatize(p) for p in palabras]
    
    # Unir los tokens en un string usando un espacio como unión
    return " ".join(palabras)