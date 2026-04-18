import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class Brain:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            print("Warning: GROQ_API_KEY not found in .env. LLM features will fail.")
        self.client = Groq(api_key=self.api_key)
        self.model = "llama-3.3-70b-versatile"
        # Conversation state
        self.history = []
        self.max_history = 10

    def analyze_intent(self, text):
        """Analyzes the text and extracts a list of structured intents/actions."""
        system_prompt = """
        You are an AI Agent's 'Brain'. Your job is to parse user voice transcripts into a structured list of actions.
        The system supports the following intents:
        1. 'create_file': Arguments: {'filename': str, 'content': str}
        2. 'write_code': Arguments: {'filename': str, 'language': str, 'code': str}
        3. 'summarize_text': Arguments: {'text': str} (if text is provided) or {'filename': str} (if a file name is mentioned to summarize)
        4. 'list_files': Arguments: {} (returns list of files in output/)
        5. 'delete_file': Arguments: {'filename': str}
        6. 'general_chat': Arguments: {'response': str} (for conversation or when no specific tool matches)

        RULES:
        - Support COMPOUND COMMANDS. If the user asks for two things, return TWO action objects.
        - ALWAYS generate the requested tool actions (create_file, write_code, etc.) if the user asks for them, even if they are repeating a previous request or if you have already done it in the history.
        - All file paths must be restricted to the 'output/' folder.
        - Return ONLY a JSON object with a key "actions" containing the list of action objects.
        - For 'summarize_text', provide a concise and high-quality summary.
        - Use context from previous messages if needed (e.g. "it", "that file").
        
        Example Output: 
        {
          "actions": [
            {"intent": "write_code", "filename": "output/hello.py", "language": "python", "code": "print('Hello')"},
            {"intent": "general_chat", "response": "I've prepared the Python script for you."}
          ]
        }
        """
        
        # Build messages with history
        messages = [{"role": "system", "content": system_prompt}]
        for msg in self.history[-self.max_history:]:
            messages.append(msg)
        messages.append({"role": "user", "content": text})

        try:
            response = self.client.chat.completions.create(
                messages=messages,
                model=self.model,
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            data = json.loads(content)
            
            # Extract actions
            actions = data.get("actions", [])
            if not isinstance(actions, list):
                actions = [actions]
            
            # Update history
            self.history.append({"role": "user", "content": text})
            # For general chat, store the response in history for context
            chat_responses = [a.get("response") for a in actions if a.get("intent") == "general_chat"]
            if chat_responses:
                self.history.append({"role": "assistant", "content": " ".join(chat_responses)})
            else:
                self.history.append({"role": "assistant", "content": "I have executed your requested actions."})

            return actions
        except Exception as e:
            print(f"Error in Brain analysis: {e}")
            return [{"intent": "general_chat", "response": f"I encountered an error while thinking: {str(e)}"}]

    def clear_history(self):
        self.history = []

if __name__ == "__main__":
    # brain = Brain()
    # print(brain.analyze_intent("Create a python script hello.py"))
    pass
