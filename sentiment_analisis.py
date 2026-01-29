import pandas as pd
import corpus
from nltk import FreqDist, bigrams
import matplotlib.pyplot as plt
from wordcloud import WordCloud

def analizar_extremos():
    conexion = corpus.obtener_conexion()
    df = pd.read_sql('SELECT * FROM comentarios_procesados', conexion)
    conexion.close()
    
    total_resenas = len(df)
    
    # Grupos polarizados
    df_detractores = df[df['calificación'] <= 2]
    df_promotores = df[df['calificación'] >= 4]
    #df_intermedio = df[df['calificación'] == 3]
    
    # Porcentaje que representan
    representatividad = (((len(df_detractores) + len(df_promotores)) / total_resenas) * 100)
    #print(f'Detractores Q: {len(df_detractores)}')
    #print(f'Promotores Q: {len(df_promotores)}')
    #print(f'Intermedio: {len(df_intermedio)}')
    #print(f'Total Q: {total_resenas}')
    return f"Análisis basado en el {representatividad:.1f}% de los datos totales (se excluyeron las reseñas de 3 estrellas)."


def analizar_negativos_y_positivos():
    conexion = corpus.obtener_conexion()
    df = pd.read_sql('SELECT * FROM comentarios_procesados', conexion)
    conexion.close()
    
    # Filtrar df por comentarios negativos (3 estrellas o menos)
    df_negativo = df[df['calificación'] <= 2]    
    palabras_negativas = " ".join(df_negativo['reseña_limpia']).split()
    frecuencia_negativa = FreqDist(palabras_negativas)
    top_10_p_neg = frecuencia_negativa.most_common(10)
    df_frec_neg = pd.DataFrame(top_10_p_neg, columns=["palabra", "conteo"])
    # BIGRAMA
    bigrama_negativo = list(bigrams(palabras_negativas))
    # 10 bigramas más comunes
    frecuencia_bigramas_negativos = FreqDist(bigrama_negativo)
    top_10_bigramas_negativos = frecuencia_bigramas_negativos.most_common(10)
    
    # Filtrar df por comentarios positivos (4 ó 5 estrellas)
    df_positivo = df[df['calificación'] >= 4]
    palabras_positivas = " ".join(df_positivo['reseña_limpia']).split()
    frecuencia_positiva = FreqDist(palabras_positivas)
    top_10_p_pos = frecuencia_positiva.most_common(10)
    df_frec_pos = pd.DataFrame(top_10_p_pos, columns=["palabra", "conteo"])
    # BIGRAMA
    bigrama_positivo = list(bigrams(palabras_positivas))
    # 10 bigramas más comunes
    frecuencia_bigramas_positivos = FreqDist(bigrama_positivo)
    top_10_bigramas_positivos = frecuencia_bigramas_positivos.most_common(10)
    
    porcentaje = analizar_extremos()
    
    # Graficar todo
    
    fig, axes = plt.subplots(2, 2, figsize=(12,6), layout='constrained')
    # Incluir leyenda sobre porcentaje en el centro abajo
    fig.text(0.5, 0.02, porcentaje, ha="center", fontsize=10, style="italic", bbox=dict(facecolor="white", alpha=0.5, edgecolor="gray"))
    # NOTA: "ha"=horizontal alignment (txt centrado), "bbox"=bounding box (necesita un diccionario)
    
    # Gráfico de palabras negativas
    axes[0,0].barh(df_frec_neg["palabra"], df_frec_neg["conteo"], color="red")
    axes[0,0].set_title("Frecuencia de palabras negativas", fontsize=14)
    axes[0,0].invert_yaxis()
    
    axes[0,1].barh(df_frec_pos["palabra"], df_frec_pos["conteo"], color="green")
    axes[0,1].set_title("Frecuencia de palabras positivas", fontsize=14)
    axes[0,1].invert_yaxis()
    
    nombres = [f'{b[0]} {b[1]}' for b, count in top_10_bigramas_negativos] # eje X, p1 y p2, contar apariciones
    valores = [count for b, count in top_10_bigramas_negativos] # contar tupla "b" en lista de bigramas
    axes[1,0].barh(nombres, valores, color="firebrick")
    axes[1,0].invert_yaxis()
    axes[1,0].set_title("Top 10 detractores (críticas)", fontsize=14)
    axes[1,0].set_xlabel("Frecuencia de aparición")
    
    nombres = [f'{b[0]} {b[1]}' for b, count in top_10_bigramas_positivos] # eje X, p1 y p2, contar apariciones
    valores = [count for b, count in top_10_bigramas_positivos] # contar tupla "b" en lista de bigramas
    axes[1,1].barh(nombres, valores, color="forestgreen")
    axes[1,1].invert_yaxis()
    axes[1,1].set_title("Top 10 promotores (éxitos)", fontsize=15)
    axes[1,1].set_xlabel("Frecuencia de aparición")
    
    plt.show()


if __name__ == "__main__":
    analizar_negativos_y_positivos()