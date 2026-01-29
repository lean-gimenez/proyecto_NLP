import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer
import pandas as pd

# Limpieza del texto
nltk.download('punkt') # Tokenizar (separar palabras)
nltk.download('punkt_tab')
nltk.download('stopwords') # Quitar palabras vacías (funcionales)
nltk.download('wordnet') # Lematización (raíces de palabras)

stop_words = set(stopwords.words('spanish'))
stop_words.update(['punta','cana','si','siempre'])
    
def limpiar_texto(texto):
    if not texto: return ""
    
    # Convertir el texto a minúsculas
    texto = texto.lower()
    
    # Convertir el string en una lista de palabras
    palabras = word_tokenize(texto)
    
    # Eliminar puntuación, caracteres especiales y stopwords (palabras funcionales)
    palabras = [p for p in palabras if p.isalnum() and p not in stop_words]
    
    # Reducir palabras a su raíz (lematización)
    # stemmer = SnowballStemmer('spanish')
    # palabras = [stemmer.stem(p) for p in palabras]
    # STEMMER ES MUY AGRESIVO
    
    # Unir los tokens en un string usando un espacio como unión
    return " ".join(palabras)


