import os
from config.settings import PATHS, GOOGLE_API_KEY
from agents.writer_agent import TechnicalWriterAgent
from agents.translator_agent import LocalizationAgent
from agents.master_agent import MasterArchitectAgent
from document_processor.file_manager import FileProcessor

# This line finds the folder where main.py is saved
# regardless of where you run the terminal from.
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def get_project_structure(root_dir=ROOT_DIR):
    structure = []
    # We use ROOT_DIR as the default starting point
    for root, dirs, files in os.walk(root_dir):
        # Filter out hidden or unnecessary folders
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['__pycache__', 'generated_docs']]
        
        level = root.replace(root_dir, '').count(os.sep)
        indent = ' ' * 4 * level
        structure.append(f"{indent}{os.path.basename(root)}/")
        
        sub_indent = ' ' * 4 * (level + 1)
        for f in files:
            if f.endswith('.py'):
                structure.append(f"{sub_indent}{f}")
    return "\n".join(structure)

def main_menu():
    print("\n--- 🤖 AutoDoc-Crew Management Console ---")
    print(f"Current Quota Awareness: Be careful, you have 20 calls/day.")
    print("1. Document a SINGLE file (2 calls)")
    print("2. Document a WHOLE directory (2 calls per file)")
    print("3. Generate MASTER Project Summary (1 call - requires existing .md files)")
    print("0. Exit")
    return input("\nSelect an option: ")

def process_single_file(processor, writer, translator, file_path):
    print(f"\n🛠️ Processing: {os.path.basename(file_path)}")
    source_code = processor.read_file_content(file_path)
    
    # English
    english_md = writer.process(source_code)
    processor.save_documentation(file_path, english_md, PATHS["output_dir"], "EN")
    
    # Spanish
    spanish_md = translator.process(english_md)
    processor.save_documentation(file_path, spanish_md, PATHS["output_dir"], "ES")
    print("✅ Done.")

def run_pipeline():
    # Init Agents
    writer = TechnicalWriterAgent(api_key=GOOGLE_API_KEY)
    translator = LocalizationAgent(api_key=GOOGLE_API_KEY)
    master = MasterArchitectAgent(api_key=GOOGLE_API_KEY)
    processor = FileProcessor(target_extension=".py")

    choice = main_menu()

    if choice == "1":
        file_path = input("Enter the full path of the .py file: ")
        
        # Validation Check
        if os.path.isdir(file_path):
            print("❌ Error: You provided a folder, but Option 1 is for a SINGLE file.")
            print("💡 Suggestion: Use Option 2 if you want to process the whole folder.")
        elif not os.path.exists(file_path):
            print("❌ Error: That file does not exist.")
        else:
            process_single_file(processor, writer, translator, file_path)

    elif choice == "2":
        target_path = input("Enter project directory (or file): ")
        
        if os.path.isfile(target_path):
            # If it's a file, just process that one file
            print("📝 You provided a file path. Switching to single-file mode...")
            process_single_file(processor, writer, translator, target_path)
        elif os.path.isdir(target_path):
            # If it's a directory, scan it
            files = processor.list_files(target_path)
            if not files:
                print("⚠️ No .py files found in that directory.")
            for f in files:
                process_single_file(processor, writer, translator, f)
        else:
            print("❌ Error: Path not found.")

    elif choice == "3":
        print("🏗️ Initiating Master Architect...")
        docs_path = PATHS["output_dir"]

        # Safety Check 1: Does the folder exist?
        if not os.path.exists(docs_path):
            print(f"❌ Error: The directory '{docs_path}' does not exist.")
            print("💡 You must document some files first using Option 1 or 2.")
            return

        # Safety Check 2: Are there English MD files to read?
        md_files = [f for f in os.listdir(docs_path) if f.endswith("_EN_doc.md")]
        
        if not md_files:
            print("❌ Error: No English documentation files found (*_EN_doc.md).")
            print("💡 The Master Architect needs these to build the project summary.")
            return

        print(f"📄 Found {len(md_files)} documentation files. Reading content...")
        
        all_md_content = ""
        for filename in md_files:
            file_full_path = os.path.join(docs_path, filename)
            # Safety Check 3: Is the file readable and not empty?
            if os.path.getsize(file_full_path) > 0:
                with open(file_full_path, 'r', encoding='utf-8') as f:
                    all_md_content += f"\n--- MODULE: {filename.replace('_EN_doc.md', '')} ---\n{f.read()}\n"
            else:
                print(f"⚠️ Warning: Skipping {filename} because it is empty.")

        if not all_md_content.strip():
            print("❌ Error: All found documentation files were empty. Call aborted.")
            return

        # If all checks pass, spend 1 API call
        print("🚀 Sending consolidated data to Gemini 2.5 Flash...")
        structure_info = "Project: AutoDoc-Crew | Scope: Local Python Agents"
        readme = master.create_master_readme(all_md_content, structure_info)
        
        with open("PROJECT_README.md", "w", encoding="utf-8") as f:
            f.write(readme)
        print("✨ Success! 'PROJECT_README.md' has been generated in the root folder.")

        print("🌍 Translating Master README to Spanish...")
        # Spend 1 call to translate the entire Master README
        spanish_readme = translator.process(readme)
        
        # Save the Spanish version
        with open("PROJECT_README_ES.md", "w", encoding="utf-8") as f:
            f.write(spanish_readme)
            
        print("✨ Success! Both 'PROJECT_README.md' and 'PROJECT_README_ES.md' are ready.")

if __name__ == "__main__":
    run_pipeline()