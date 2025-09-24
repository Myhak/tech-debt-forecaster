from .base_strategy import RecommendationStrategy

class MicroserviceStrategy(RecommendationStrategy):
    def generate(self, prediction: dict) -> dict:
        if prediction.get("risk") == "HIGH":
            return {
                "text": f"Модуль имеет высокий риск технического долга. Прогноз: {prediction['td_30d']:.1f} условных единиц.",
                "action": "refactor",
                "priority": "high"
            }
        return {"text": "Всё в порядке", "action": "none"}