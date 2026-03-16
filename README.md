# Introducción a Prefect - Pipeline ETL

Este repositorio contiene un ejemplo básico de un flujo de trabajo (Workflow) utilizando **Prefect** para orquestar un proceso de Extracción, Transformación y Carga (ETL).

## Descripción del Proyecto
El script extrae datos de prueba desde la API pública `jsonplaceholder.cypress.io`, procesa la información para obtener campos específicos (ID y Título con formato), y simula la carga de los datos resultantes.

## Ejecución
Para correr el flujo, asegúrate de tener instaladas las librerías `prefect` y `requests`, y ejecuta:
`python tarea_prefect.py`

---
**Autor:** Muro Villegas Alan Lorenzo