```markdown
## Visión general:
Este archivo define un agente responsable de orquestar la generación de un `PROJECT_README.md` completo aprovechando un modelo de IA generativa. Sintetiza los detalles de la estructura del proyecto y los resúmenes de módulos individuales en un único punto de entrada de documentación cohesivo.

## Clases:
*   `MasterArchitectAgent`: Gestiona la conexión a un cliente de IA generativa y orquesta la creación de un README maestro del proyecto proporcionando prompts estructurados a un modelo de IA.

## Funciones y métodos:
| Nombre | Parámetros | Responsabilidad |
|---|---|---|
| `__init__` | `self`, `api_key` | Inicializa el `MasterArchitectAgent` configurando el cliente de IA generativa con la `api_key` proporcionada y definiendo el modelo de IA específico (`gemini-2.5-flash`) a utilizar para la generación de contenido. |
| `create_master_readme` | `self`, `all_markdown_summaries`, `project_tree` | Construye un prompt detallado para el modelo de IA generativa, incorporando el `project_tree` general y los `all_markdown_summaries` individuales. Luego envía este prompt al modelo de IA configurado para generar y devolver el contenido para el `PROJECT_README.md`. |
```