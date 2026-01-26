import sqlite3
import recursos
import corpus
import pandas as pd

def procesamiento_del_corpus():
    # Conexión y carga/lectura
    conexion = corpus.obtener_conexion()
    
    try:
        df = pd.read_sql('SELECT * FROM tabla_reseñas', conexion)
        
        # Aplicar NLTK
        print('Procesando corpus...')
        df['reseña_limpia'] = df['reseña'].apply(recursos.limpiar_texto)
        
        # Guardar resultados
        df.to_sql('comentarios_procesados', conexion, if_exists='replace', index=False)
        print('Resultados guardados en la DB.')
        
    finally:
        conexion.close()
        print('Conexión cerrada.')

if __name__ == '__main__':
    procesamiento_del_corpus()