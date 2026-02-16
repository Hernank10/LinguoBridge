from typing import List, Dict

class CorrectionService:
    @staticmethod
    def get_feedback(text: str, target_level: str) -> Dict:
        """
        Analiza el texto del estudiante y devuelve sugerencias.
        En el futuro, aquí conectaremos con la API de Google Gemini.
        """
        words = text.split()
        word_count = len(words)
        
        # Lógica de ejemplo: detección de frases comunes
        suggestions = []
        if "I am go to" in text:
            suggestions.append("Sugerencia: Usa 'I am going to' para el futuro próximo.")
        
        if word_count < 5:
            score = 3.0
            msg = "El texto es demasiado corto para una evaluación precisa."
        elif word_count < 20:
            score = 7.0
            msg = "Buen intento, intenta expandir tus ideas con más adjetivos."
        else:
            score = 9.0
            msg = "¡Excelente fluidez! Estás demostrando un buen dominio del nivel " + target_level

        return {
            "score": score,
            "word_count": word_count,
            "feedback": msg,
            "suggestions": suggestions,
            "language_detected": "Bilingual/English"
        }
