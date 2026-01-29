import pandas as pd
import corpus
from nltk import FreqDist
import matplotlib.pyplot as plt
from wordcloud import WordCloud

def analizar_frecuencia():
    conexion = corpus.obtener_conexion()
    df = pd.read_sql('SELECT * FROM comentarios_procesados', conexion)
    conexion.close()
    
    # Lista del total de palabras (cuando encuentre un espacio, cambia de item y pone una coma)
    todas_las_palabras = " ".join(df['reseña_limpia']).split()
    
    # Conteo de frecuencias
    frecuencia = FreqDist(todas_las_palabras)
    
    # Filtrar las 10 más usadas. Lista de tuplas [(,),(,)]
    top_10_palabras = frecuencia.most_common(10)
    
    # Convertir la lista de tuplas en un DF.
    df_frec = pd.DataFrame(top_10_palabras, columns=['palabra','conteo'])
    
    # Graficar
    fig, ax = plt.subplots(figsize=(8,10), layout='constrained')
    # Gráfico de barras horizontal, x=palabra, y=conteo
    ax.barh(df_frec['palabra'], df_frec['conteo'], color='skyblue')
    ax.invert_yaxis() # la más frecuente sale arriba
    
    #-------------------------------
    
    # Wordcloud
    # Unir todo el texto en un gran párrafo
    texto_total = " ".join(df['reseña_limpia'].astype(str))
    
    # Crear Objeto wordcloud
    nube = WordCloud(
        width = 800,
        height = 400,
        background_color = "white",
        colormap= "Dark2"
    ).generate(texto_total)
    
    fig, ax = plt.subplots(figsize=(10,5), layout='constrained')
    ax.imshow(nube, interpolation="bilinear") # Mostrar imagen - Suaviza imagen
    ax.axis("off") # Quitar números de los ejes
    plt.title("Nube de palabras: Reseñas", fontsize=16)
    plt.show()



def analizar_calificaciones():
    conexion = corpus.obtener_conexion()
    df = pd.read_sql('SELECT * FROM comentarios_procesados', conexion)
    conexion.close()
    
    # Agrupar por hotel y calificación. Contar cuantas opiniones de cada puntaje.
    df_calificaciones = df.groupby(['nombre_hotel','calificación']).size()
    
    # Reestructurar el df y llenar vacíos con 0
    df_tabla = df_calificaciones.unstack(fill_value=0)
    
    # Crear nueva columna "total". Sumar todas las calificaciones para ver qué hoteles tienen más reseñas. 
    df_tabla["total"] = df_tabla.sum(axis=1)
    
    # Ordenar df y seleccionar los 10 con más reseñas. "by=total" = eje X.  Borrar columna "total".
    top_10 = df_tabla.sort_values(by="total", ascending=False).head(10).drop(columns='total')
    
    # Graficar con barras apiladas
    fig, ax = plt.subplots(figsize=(10,7), layout='constrained')
    # Color RdYlGn pinta todo en una gama de rojo, amarillo y verde, siendo rojo=1, amarillo=3 y verde=5.
    top_10.plot(kind='barh', stacked=True, colormap='RdYlGn', ax=ax)
    ax.set_title('Análisis de calificaciones: 10 hoteles más populares')
    ax.set_xlabel('Total de reseñas')
    ax.set_ylabel('Hotel')
    # NOTA: bbox_to_anchor = eje x (1.05 se sale del graf por la der), eje y (1=techo del graf), 
    ax.legend(title='Estrellas', bbox_to_anchor=(1.05,1), loc='upper left')
    plt.show()


if __name__ == '__main__':
    analizar_frecuencia()
    analizar_calificaciones()
