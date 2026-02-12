import os
from pathlib import Path

class FileProcessor:
    def __init__(self, target_extension=".py"):
        self.target_extension = target_extension

    def list_files(self, directory_path):
        """
        Recursively finds all files with the target extension.
        """
        path = Path(directory_path)
        return [str(f) for f in path.rglob(f"*{self.target_extension}") if ".venv" not in str(f)]

    def read_file_content(self, file_path):
        """
        Reads the content of a single file safely.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            return f"Error reading file {file_path}: {e}"

    def save_documentation(self, original_path, documentation, output_base_dir, lang_suffix="EN"):
        """
        Saves the documentation with a language-specific suffix and fancy folder structure.
        """
        original_name = Path(original_path).stem
        
        # We ensure the base directory (e.g., 'Documentation_Set') exists
        output_dir = Path(output_base_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        # New naming convention: filename_EN_doc.md or filename_ES_doc.md
        output_file = output_dir / f"{original_name}_{lang_suffix}_doc.md"

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(documentation)
            
        return str(output_file)