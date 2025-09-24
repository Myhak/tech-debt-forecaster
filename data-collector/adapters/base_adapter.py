# data-collector/adapters/base_adapter.py
from abc import ABC, abstractmethod
from typing import Dict

class DataSourceAdapter(ABC):
    @abstractmethod
    def normalize(self, raw_event: Dict) -> Dict:
        """Преобразует сырое событие в нормализованный формат"""
        pass

    # fetch_events теперь не обязателен
    def fetch_events(self, since: str):
        """Опционально: фоновая синхронизация (не используется в вебхуках)"""
        raise NotImplementedError("Метод fetch_events не реализован")
