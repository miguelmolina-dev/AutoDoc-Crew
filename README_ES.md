# AutoDoc-Crew: Sistema de Documentación Automatizada

## Visión General del Proyecto

AutoDoc-Crew es un sistema sofisticado diseñado para automatizar la generación de documentación técnica completa para bases de código Python. Aprovecha un "equipo" (crew) de agentes de IA especializados, cada uno con un rol distinto, orquestados para producir documentación detallada a nivel de módulo y un archivo `README` de proyecto de alto nivel. Este sistema agiliza el proceso de documentación, garantizando coherencia, precisión y soporte multi-idioma.

## Visión General de la Arquitectura: El Equipo de Documentación

El núcleo de AutoDoc-Crew reside en su arquitectura de agentes colaborativos, donde entidades de IA especializadas trabajan en conjunto para lograr una documentación de extremo a extremo.

*   **Agente Escritor Técnico (`TechnicalWriterAgent`):** Este agente es el documentador fundamental. Su responsabilidad principal es analizar el código fuente Python en bruto y generar documentación técnica detallada y estructurada en inglés. Actúa como un arquitecto técnico senior, extrayendo información clave sobre clases, funciones y lógica general, presentándola en un formato claro y conciso.

*   **Agente de Localización (`LocalizationAgent`):** Una vez que se produce la documentación en inglés, interviene el Agente de Localización. Este agente está especializado en traducir contenido técnico en Markdown del inglés a otros idiomas especificados (por ejemplo, español). Está diseñado para mantener la integridad de los fragmentos de código, los identificadores y los elementos estructurales (como tablas) durante la traducción, garantizando precisión y legibilidad para diversas audiencias.

*   **Agente Arquitecto Maestro (`MasterArchitectAgent`):** El Arquitecto Maestro sirve como el principal resumidor y sintetizador del proyecto. Toma la documentación individual a nivel de módulo (o sus resúmenes) y la estructura general del proyecto, y luego sintetiza esta información en un `PROJECT_README.md` coherente y de alto nivel. Este `README` proporciona un punto de entrada a la base de código, ofreciendo una visión general arquitectónica y una guía de sus componentes.

Estos agentes son orquestados por el script `main.py`, que también se integra con un `FileProcessor` para operaciones del sistema de archivos y un `CodeSplitter` para manejar grandes entradas de código. Este enfoque modular permite flujos de trabajo flexibles, desde documentar archivos individuales hasta generar una visión general completa del proyecto en múltiples idiomas.

## Guía de Directorios

La estructura del proyecto está organizada para facilitar una clara separación de responsabilidades, albergando agentes, utilidades y configuración de manera lógica.

```
AutoDoc-Crew/
├── main.py                     # Orquestación central e interfaz CLI
├── file_manager.py             # Gestiona operaciones del sistema de archivos (leer, escribir, listar)
├── master_agent.py             # Agente Arquitecto Maestro para la generación de PROJECT_README.md
├── settings.py                 # Configuración central para rutas, ajustes de LLM, etc.
├── text_splitter.py            # Utilidad para dividir archivos de código grandes en fragmentos
├── translator_agent.py         # Agente de Localización para traducir documentación
├── writer_agent.py             # Agente Escritor Técnico para generar documentación en inglés
├── .env                        # Variables de entorno (ej., claves API)
├── Documentation_Set/             # Directorio de salida para toda la documentación generada a nivel de módulo
│   ├── module_name_en_doc.md   # Ejemplo: Documentación en inglés para un módulo
│   └── module_name_es_doc.md   # Ejemplo: Documentación en español para un módulo
└── PROJECT_README.md           # Este README maestro del proyecto generado por el Arquitecto Maestro
```

## Resumen de Componentes

La siguiente tabla proporciona una visión concisa de cada módulo de Python dentro del proyecto AutoDoc-Crew.

| Módulo               | Descripción general                                                                                                                                                                                            |
| :------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `file_manager.py`    | Abstrae operaciones comunes del sistema de archivos, incluyendo listar archivos recursivamente, leer contenido de forma segura y guardar la documentación generada en rutas estructuradas.                         |
| `main.py`            | Sirve como el componente central de orquestación, proporcionando una interfaz de línea de comandos para que los usuarios interactúen con los agentes de IA y automaticen los flujos de trabajo de generación de documentación. |
| `master_agent.py`    | Define el `MasterArchitectAgent`, responsable de orquestar la generación de un `PROJECT_README.md` completo sintetizando la estructura del proyecto y los resúmenes de módulos individuales.                        |
| `settings.py`        | Un centro de configuración central que define los ajustes del proyecto, carga variables de entorno, configura los parámetros de interacción de LLM y establece rutas de directorio cruciales.                       |
| `text_splitter.py`   | Proporciona la clase de utilidad `CodeSplitter`, diseñada para dividir cadenas largas de código en fragmentos más pequeños y manejables adecuados para su procesamiento por modelos de IA.                          |
| `translator_agent.py`| Define el `LocalizationAgent`, que traduce documentación técnica en Markdown del inglés al español, aprovechando la IA generativa mientras preserva la integridad estructural.                                  |
| `writer_agent.py`    | Define el `TechnicalWriterAgent`, responsable de generar programáticamente documentación técnica estructurada para contenido de código Python utilizando un modelo de IA generativa.                           |

## Documentación Generada

La documentación técnica detallada para módulos individuales, disponible tanto en inglés como en español, se puede encontrar en el directorio `Documentation_Set/`. La documentación de cada módulo se guarda con un sufijo específico del idioma (por ejemplo, `module_name_en_doc.md`, `module_name_es_doc.md`).

## 🚀 ¿Cómo se usa?

1. **Clona el Repositorio:**
   ```bash
   git clone https://github.com/miguelmolina-dev/AutoDoc-Crew.git
   cd AutoDoc-Crew
   ```

2. **Prepara el entorno:**

   Crea un archivo .env en la carpeta raíz y añade el código de tu API:
   ```bash
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

3. **Instala las librerías requeridas:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Corre el código:**

   ```bash
   python main.py
   ```
