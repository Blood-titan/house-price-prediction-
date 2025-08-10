"""MAIN FILE"""

import os
import pandas as pd
import numpy as np
import streamlit as st

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

st.title("🏠 House-Pricing-Prediction")

# User inputs
bedrooms = st.number_input("Bedrooms", min_value=0, max_value=10)
area = st.number_input("Area (sq ft)", min_value=0, max_value=10000)
parking = st.number_input("Parking Spaces", min_value=0, max_value=10)
bathrooms = st.number_input("Bathrooms", min_value=0, max_value=10)
guestrooms = st.number_input("Guestrooms", min_value=0, max_value=10)
basement = st.number_input("Basement", min_value=0, max_value=10)
furniture_button = st.selectbox(
    "furniture", ["furniture", "No furniture", "semi furniture"]
)
FURNITURE = None
if furniture_button == "furniture":
    FURNITURE = 2
elif furniture_button == "No furniture":
    FURNITURE = 0
else:
    FURNITURE = 1


csv = os.path.join(os.getcwd(), "data", "Housing.csv")
df = pd.read_csv(csv)
df = df.dropna()


X = df.drop(columns=["price"])
y = df["price"]


X_train, X_test, y_train, y_test = train_test_split(X, y)


model = LinearRegression()
model.fit(X_train, y_train)


if st.button("Predict Price"):
    input_data = np.array(
        [[area, bedrooms, bathrooms, guestrooms, basement, parking, FURNITURE]]
    )
    price_pred = model.predict(input_data)[0]
    st.success(f"Estimated Price: ₹{price_pred:,.2f}")
