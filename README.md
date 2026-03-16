# 🚀 Orquestación de Flujos de Trabajo con Prefect (Pipeline ETL)

Este repositorio contiene la implementación de un flujo de trabajo (Workflow) automatizado utilizando **Prefect**, como parte del estudio de sistemas de gestión de flujos y tolerancia a fallos. 

El objetivo principal de este proyecto es demostrar la separación entre la **Ingeniería Positiva** (el código que cumple el objetivo de negocio) y la **Ingeniería Negativa** (la infraestructura subyacente que maneja reintentos, dependencias y asegura que el sistema pueda "fallar exitosamente").

## 📋 Descripción del Proyecto

El script implementa un pipeline ETL (Extract, Transform, Load) básico consumiendo una API pública de pruebas. Utiliza la sintaxis moderna de Prefect 2.x (mediante los decoradores `@flow` y `@task`) para orquestar y monitorear la ejecución de cada fase.

### 🔄 Arquitectura del Flujo (Tasks)

El flujo de trabajo, denominado `ETL JSONPlaceholder Cypress`, se compone de tres tareas principales con dependencias secuenciales:

1. **`extract_posts` (Extract):** Realiza una petición HTTP GET a la API `jsonplaceholder.cypress.io/posts` para extraer un conjunto de datos crudos en formato JSON.
2. **`filter_and_format` (Transform):** Recibe los datos crudos, aísla los primeros 3 registros para optimizar el procesamiento, limpia los saltos de línea innecesarios en los cuerpos de texto y estandariza el formato de los títulos.
3. **`save_posts` (Load):** Simula la carga de los datos procesados en un sistema de destino, mostrando la información estructurada en la consola.

## 🛠️ Tecnologías Utilizadas

* **Python 3.x**
* **Prefect:** Framework de orquestación de flujos de trabajo.
* **Requests:** Librería para el manejo de peticiones HTTP.

## ⚙️ Instalación y Requisitos

Para clonar y ejecutar este proyecto localmente, necesitas tener Python instalado. Sigue estos pasos:

1. Clona el repositorio:
   ```bash
   git clone [https://github.com/Alanmv12/tarea-prefect-etl.git](https://github.com/Alanmv12/tarea-prefect-etl.git)
   cd tarea-prefect-etl