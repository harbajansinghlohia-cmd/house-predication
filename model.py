import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
try:
    data = pd.read_csv('data.csv')
except FileNotFoundError:
    raise Exception("❌ data.csv file not found. Make sure it is in the same folder as model.py")

# Check required columns
required_columns = ['area', 'bedrooms', 'bathrooms', 'price']
for col in required_columns:
    if col not in data.columns:
        raise Exception(f"❌ Column '{col}' not found in data.csv")

# Features (inputs) and target (output)
X = data[['area', 'bedrooms', 'bathrooms']]
y = data['price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Prediction function
def predict_price(area, bedrooms, bathrooms):
    try:
        # Convert input into DataFrame (avoids sklearn warning)
        input_data = pd.DataFrame([[area, bedrooms, bathrooms]],
                                  columns=['area', 'bedrooms', 'bathrooms'])

        prediction = model.predict(input_data)
        return round(prediction[0], 2)

    except Exception as e:
        return f"Error: {str(e)}"