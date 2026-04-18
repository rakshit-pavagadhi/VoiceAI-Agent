import os

class Tools:
    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def execute_action(self, action, brain=None):
        """Executes a single structured action."""
        intent = action.get("intent")
        
        if intent == "create_file":
            return self.create_file(action.get("filename"), action.get("content"))
        
        elif intent == "write_code":
            return self.create_file(action.get("filename"), action.get("code"))
        
        elif intent == "list_files":
            return self.list_files()
        
        elif intent == "delete_file":
            return self.delete_file(action.get("filename"))

        elif intent == "summarize_text":
            text_to_sum = action.get("text")
            if not text_to_sum and action.get("filename"):
                # Read from file
                file_path = self._sanitize_path(action.get("filename"))
                if os.path.exists(file_path):
                    with open(file_path, "r") as f:
                        text_to_sum = f.read()
                else:
                    return f"Error: File {file_path} not found for summarization."
            
            if brain and text_to_sum:
                # Use brain to summarize more precisely
                summary_actions = brain.analyze_intent(f"Provide a brief, professional summary of this text: {text_to_sum}")
                # Look for general_chat or return raw string
                for a in summary_actions:
                    if a.get("intent") == "general_chat":
                        return a.get("response")
                return str(summary_actions)
            return "Error: Could not summarize (no brain or text provided)."

        elif intent == "general_chat":
            return action.get("response")
        
        return f"Unknown intent: {intent}"

    def _sanitize_path(self, filename):
        """Ensures the file is within the output directory."""
        if not filename:
            return None
        base_name = os.path.basename(filename)
        return os.path.join(self.output_dir, base_name)

    def create_file(self, filename, content):
        """Safely creates a file in the output directory."""
        safe_path = self._sanitize_path(filename)
        if not safe_path:
            return "Error: Invalid filename."
        
        try:
            with open(safe_path, "w") as f:
                f.write(content)
            return f"Successfully created/updated file: {os.path.basename(safe_path)}"
        except Exception as e:
            return f"Error creating file {safe_path}: {e}"

    def list_files(self):
        """Lists all files in the output directory."""
        try:
            files = os.listdir(self.output_dir)
            if not files:
                return "The output folder is currently empty."
            return "Files in output folder: " + ", ".join(files)
        except Exception as e:
            return f"Error listing files: {e}"

    def delete_file(self, filename):
        """Deletes a file from the output directory."""
        safe_path = self._sanitize_path(filename)
        if not safe_path or not os.path.exists(safe_path):
            return f"Error: File {filename} not found."
        
        try:
            os.remove(safe_path)
            return f"Successfully deleted file: {os.path.basename(safe_path)}"
        except Exception as e:
            return f"Error deleting file: {e}"

if __name__ == "__main__":
    pass
