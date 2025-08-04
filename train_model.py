
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

# Load dataset
df = pd.read_csv("data/shopping_data.csv")
X = df.drop("carbon_emission", axis=1)
y = df["carbon_emission"]

# Categorical and numeric features
categorical = ["item_category", "delivery_type"]
numerical = ["return_rate", "items_ordered"]

# Preprocessing and pipeline
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(), categorical)
], remainder='passthrough')

pipeline = Pipeline([
    ("preprocess", preprocessor),
    ("model", RandomForestRegressor())
])

# Train the model
pipeline.fit(X, y)

# Save the model
joblib.dump(pipeline, "model/model.pkl")
print("Model trained and saved!")
