import sqlite3
import pandas as pd

# Constantes
NOMBRE_DB = "proyecto_nlp.db"
URL_DATASET = "hf://datasets/beltrewilton/punta-cana-spanish-reviews/punta_cana.csv"

def descargar_y_guardar_corpus():
    print("Conectando al Hub de Hugging Face...")
    
    # Conexión con el Hub
    df = pd.read_csv(URL_DATASET)
    
    # Renombrar columnas
    df = df.rename(columns={"hotel_name":"nombre_hotel", "location": "región", "wrote": "fecha", "rating":"calificación", "title":"título", "review_text":"reseña"})
        
    # Guardar como DB
    conexion = sqlite3.connect(NOMBRE_DB)
    df.to_sql('tabla_reseñas', conexion, if_exists='replace', index=False)
    conexion.close()
    
    print(f'¡Dataset descargado y guardado como "proyecto_nlp.db"! Filas: {len(df)}.')

def obtener_conexion():
    return sqlite3.connect(NOMBRE_DB)

if __name__ == "__main__":
    descargar_y_guardar_corpus()