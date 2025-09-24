import mlflow
import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
from sklearn.metrics import r2_score

# Заглушка: в реальности — загрузка из БД/Kafka
data = pd.DataFrame({
    'prmt': [50, 100, 200],
    'cvr': [0.2, 0.5, 0.6],
    'bc': [0.1, 0.4, 0.5],
    'td': [5, 15, 25]
})

X = data[['prmt', 'cvr', 'bc']]
y = data['td']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

with mlflow.start_run():
    model = XGBRegressor()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    mlflow.log_metric("r2", r2_score(y_test, y_pred))
    mlflow.sklearn.log_model(model, "td_forecast")
    
print("✅ Модель обучена и залогирована в MLflow")
