import pandas as pd
import corpus
from nltk import FreqDist

def analizar_frecuencia():
    conexion = corpus.obtener_conexion()
    df = pd.read_sql('SELECT * FROM comentarios_procesados', conexion)
    conexion.close()
    
    # Lista del total de palabras (cuando encuentre un espacio, cambia de item y pone una coma)
    todas_las_palabras = " ".join(df['reseña_limpia']).split()
    
    # Conteo de frecuencias
    frecuencia = FreqDist(todas_las_palabras)
    
    print('Top 10 palabras más usadas en el corpus:')
    print(frecuencia.most_common(10))

if __name__ == '__main__':
    analizar_frecuencia()