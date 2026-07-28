import re

class TextCleaner:
    @staticmethod
    def clean(text: str) -> str:
        if not text:
            return ""
        
        # Zeilen bereinigen und Leerzeichen normalisieren
        lines = [line.strip() for line in text.splitlines()]
        cleaned_lines = [line for line in lines if line]
        cleaned_text = "\n".join(cleaned_lines)
        
        # Mehrfache Leerzeichen/Tabs reduzieren
        cleaned_text = re.sub(r'[ \t]+', ' ', cleaned_text)
        
        return cleaned_text.strip()
