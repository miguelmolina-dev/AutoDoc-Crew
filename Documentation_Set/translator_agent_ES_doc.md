## Resumen:
Este archivo define la clase `LocalizationAgent`, que es responsable de traducir documentación técnica escrita en Markdown del inglés al español. Utiliza el servicio de IA generativa de Google, específicamente el modelo `gemini-2.5-flash`, para realizar la traducción mientras se adhiere a reglas específicas como preservar identificadores entre backticks y mantener estructuras de tabla.

## Clases:
*   `LocalizationAgent`: Gestiona la interacción con el servicio de IA generativa de Google para traducir contenido Markdown en inglés al español.

## Funciones y Métodos:
| Nombre | Parámetros | Responsabilidad |
| :------------------------- | :--------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `__init__` | `api_key` (str) | Inicializa el `LocalizationAgent` creando una instancia de `genai.Client` con la clave API proporcionada y configurando el `model_id` específico para la traducción, que es `gemini-2.5-flash`. |
| `process` | `english_markdown` (str) | Construye un prompt detallado para el modelo de IA, instruyéndolo para que actúe como traductor técnico, traduzca el `english_markdown` dado al español, y preserve críticamente los identificadores entre backticks y las estructuras de tabla. Luego envía este prompt al modelo de IA generativa de Google configurado y devuelve el texto traducido. |