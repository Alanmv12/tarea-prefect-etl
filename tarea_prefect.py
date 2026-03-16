import requests
from prefect import task, flow

# 1. Extracción (Extract)
@task
def extract_posts():
    print("Extrayendo posts desde JSONPlaceholder...")
    response = requests.get("https://jsonplaceholder.cypress.io/posts")
    return response.json()

# 2. Transformación (Transform)
@task
def filter_and_format(raw_posts):
    print("Filtrando los primeros 3 posts y formateando...")
    transformed = []
    
    for post in raw_posts[:3]:
        transformed.append({
            'id_publicacion': post['id'],
            'titulo': post['title'].capitalize(),
            'cuerpo': post['body'].replace('\n', ' ') 
        })
    return transformed

# 3. Carga (Load)
@task
def save_posts(formatted_posts):
    print("\n--- Posts Listos para Guardar ---")
    for post in formatted_posts:
        print(f"ID: {post['id_publicacion']} | Título: {post['titulo']}")
    print("---------------------------------")

# Construimos el Flujo usando el nuevo decorador @flow
@flow(name="ETL JSONPlaceholder Cypress")
def mi_flujo_etl():
    datos_crudos = extract_posts()
    datos_procesados = filter_and_format(datos_crudos)
    save_posts(datos_procesados)

# Ejecutamos el flujo
if __name__ == "__main__":
    mi_flujo_etl()
