import mlflow
import numpy as np

# Загрузка модели (в реальности — из MLflow)
def load_model():
    # model = mlflow.pyfunc.load_model("models:/td_forecast/Production")
    # Для заглушки:
    class DummyModel:
        def predict(self, X):
            return [{"td_30d": 15.2, "risk": "HIGH"}]
    return DummyModel()

model = load_model()

def predict_debt(event: dict) -> dict:
    # В реальности: извлечение фич из event и БД
    features = np.array([[1.0, 0.5, 10]])  # заглушка
    return model.predict(features)[0]