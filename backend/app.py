import pickle
from sklearn.linear_model import LinearRegression
import pandas as pd

# Load dataset
df = pd.read_excel('./data/car_data.xls')  # no extra space at the start

# Select features and target
X = df[['feature1', 'feature2']]
y = df['price']

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Save trained model
with open('./data/LinearRegressionModel.pkl', 'wb') as f:
    pickle.dump(model, f)