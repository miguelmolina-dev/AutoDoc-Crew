Aquí tienes la traducción de la documentación:

## Resumen:
Este script (`main.py`) sirve como el componente central de orquestación para el sistema AutoDoc-Crew. Proporciona una interfaz de línea de comandos para que los usuarios interactúen con varios agentes de IA (Escritor Técnico, Localización, Arquitecto Maestro) y un procesador de archivos. Su propósito principal es automatizar la generación de documentación para código Python, incluyendo documentación de archivo único, documentación a nivel de directorio (en múltiples idiomas) y un `README` maestro de proyecto consolidado.

## Clases:
-   `TechnicalWriterAgent`: Responsable de generar documentación técnica detallada para un código fuente dado, típicamente en inglés.
-   `LocalizationAgent`: Responsable de traducir la documentación existente de un idioma (ej., inglés) a otro (ej., español).
-   `MasterArchitectAgent`: Responsable de sintetizar múltiples archivos de documentación en un resumen de proyecto de alto nivel, completo o `README`.
-   `FileProcessor`: Gestiona operaciones del sistema de archivos como leer contenido de archivos, listar archivos dentro de un directorio y guardar la documentación generada en rutas de salida especificadas.

## Funciones y Métodos:

| Nombre | Parámetros | Responsabilidad |
| :---------------------- | :-------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `get_project_structure` | `root_dir` (predeterminado `ROOT_DIR`) | Escanea un directorio dado de forma recursiva, filtrando carpetas ocultas o innecesarias, y devuelve una cadena formateada que representa la estructura de directorios y archivos del proyecto, resaltando específicamente los archivos Python. |
| `main_menu` | Ninguno | Muestra el menú interactivo principal al usuario, describiendo las opciones de documentación disponibles y solicita la entrada del usuario para seleccionar un flujo de trabajo. |
| `process_single_file` | `processor`, `writer`, `translator`, `file_path` | Orquesta el ciclo de vida completo de la documentación para un único archivo Python. Lee el archivo, genera documentación en inglés usando el `writer`, la guarda, luego traduce la documentación en inglés a español usando el `translator`, y guarda la versión en español. |
| `run_pipeline` | Ninguno | Inicializa los agentes de IA necesarios (`TechnicalWriterAgent`, `LocalizationAgent`, `MasterArchitectAgent`) y un `FileProcessor`. Luego presenta el `main_menu` al usuario y ejecuta el flujo de trabajo de documentación elegido, incluyendo la validación de entrada y el manejo de errores para operaciones de archivos y directorios. |