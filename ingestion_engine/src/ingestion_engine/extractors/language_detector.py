try:
    from langdetect import detect, DetectorFactory
    DetectorFactory.seed = 0
    HAS_LANGDETECT = True
except ImportError:
    HAS_LANGDETECT = False

class LanguageDetector:
    @staticmethod
    def detect_language(text: str) -> str:
        if not text or len(text.strip()) < 3:
            return "und"
            
        if HAS_LANGDETECT:
            try:
                return detect(text)
            except Exception:
                return "und"
                
        return "en"
