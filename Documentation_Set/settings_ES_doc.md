## Resumen:
Este archivo sirve como un centro de configuración central, definiendo varias configuraciones y rutas para un proyecto. Carga variables de entorno, configura la interacción con Modelos de Lenguaje Grande (LLM), establece preferencias de documentación y define rutas de directorio cruciales, asegurando su existencia.

## Clases:
No se definen clases en este archivo.

## Funciones y Métodos:
| Nombre | Parámetros | Responsabilidad |
|---|---|---|
| `load_dotenv` | | Carga variables de entorno desde un archivo `.env` en el entorno del proceso actual. |
| `Path.mkdir` | `parents=True`, `exist_ok=True` | Crea el directorio especificado por el objeto `Path` (`PATHS["output_dir"]`), incluyendo cualquier directorio padre necesario, y no genera un error si el directorio ya existe. |