from abc import ABC, abstractmethod

class RecommendationStrategy(ABC):
    @abstractmethod
    def generate(self, prediction: dict) -> dict:
        pass
