from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib
import os

# Veriyi yükle
housing = fetch_california_housing()
X, y = housing.data, housing.target

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Modeli eğit
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Doğruluğu gör
score = model.score(X_test, y_test)
print(f"Model R2 score: {score:.2f}")

# Kaydet
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/housing_model.pkl")
print("Model kaydedildi: models/housing_model.pkl")