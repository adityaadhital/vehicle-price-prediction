import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

from xgboost import XGBRegressor

# 1. Load data
df = pd.read_csv('./data/car_data.csv')

# 2. Features and target
X = df[['symboling', 'horsepower', 'citympg', 'highwaympg']]
y = df['price']

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Function to calculate MAPE
def calculate_mape(y_true, y_pred):
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100


# ==============================
# 1️⃣ Linear Regression
# ==============================
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_pred = lr_model.predict(X_test)

lr_rmse = np.sqrt(mean_squared_error(y_test, lr_pred))
lr_mape = calculate_mape(y_test, lr_pred)

print("Linear Regression")
print("RMSE:", lr_rmse)
print("MAPE:", lr_mape)


# ==============================
# 2️⃣ Random Forest
# ==============================
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

rf_rmse = np.sqrt(mean_squared_error(y_test, rf_pred))
rf_mape = calculate_mape(y_test, rf_pred)

print("\nRandom Forest")
print("RMSE:", rf_rmse)
print("MAPE:", rf_mape)


# ==============================
# 3️⃣ XGBoost
# ==============================
xgb_model = XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
xgb_model.fit(X_train, y_train)

xgb_pred = xgb_model.predict(X_test)

xgb_rmse = np.sqrt(mean_squared_error(y_test, xgb_pred))
xgb_mape = calculate_mape(y_test, xgb_pred)

print("\nXGBoost")
print("RMSE:", xgb_rmse)
print("MAPE:", xgb_mape)


# ==============================
# Save best model
# ==============================

models = {
    "LinearRegression": lr_rmse,
    "RandomForest": rf_rmse,
    "XGBoost": xgb_rmse
}

best_model = min(models, key=models.get)

print("\nBest Model:", best_model)

if best_model == "LinearRegression":
    model = lr_model
elif best_model == "RandomForest":
    model = rf_model
else:
    model = xgb_model


with open('./data/best_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Best model saved successfully!")
