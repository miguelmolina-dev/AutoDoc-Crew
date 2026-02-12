from google import genai

class MasterArchitectAgent:
    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.5-flash"

    def create_master_readme(self, all_markdown_summaries, project_tree):
        prompt = f"""
        You are a Senior Technical Content Director. Your mission is to create a 
        master PROJECT_README.md that serves as the entry point for this codebase.

        <project_structure>
        {project_tree}
        </project_structure>

        <module_summaries>
        {all_markdown_summaries}
        </module_summaries>

        STRICT INSTRUCTIONS:
        1. ARCHITECTURE OVERVIEW: Explain the "Crew" concept—how the Technical Writer, Localization Agent, and Master Architect work together.
        2. DIRECTORY GUIDE: Use the <project_structure> to explain where everything lives.
        3. COMPONENT TABLE: Create a table summarizing each module based on <module_summaries>.
        4. DOCUMENTATION LINKS: Mention that detailed docs in English and Spanish are available in the `generated_docs/` folder.
        5. TONE: Professional, concise, and architectural.
        6. OUTPUT: Only the Markdown content. No greetings or chatty text.
        """
        
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=prompt
        )
        return response.text