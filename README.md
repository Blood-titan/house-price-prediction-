Here’s a `README.md` you can include with your Streamlit house price prediction app:

```markdown
# 🏠 House Pricing Prediction App
https://house-price-predictio.streamlit.app/

This is a **Streamlit-based web application** that predicts house prices based on user inputs such as the number of bedrooms, area, parking spaces, and more. The app uses **Linear Regression** from `scikit-learn` to train a model on the provided housing dataset.

---

## 📦 Project Features
- Interactive UI to input house details
- Predicts estimated price instantly
- Encodes furniture status as numeric values
- Trained on your local `Housing.csv` dataset
- Built using:
  - Python
  - Pandas, NumPy
  - Scikit-learn
  - Streamlit

---

## 📂 Project Structure
```

project/
│
├── data/
│   └── Housing.csv          # Dataset file
├── app.py                   # Streamlit app code
└── README.md                # Project documentation

````

---

## ⚙️ Installation

1. **Clone the repository**  
```bash
git clone https://github.com/yourusername/house-pricing-prediction.git
cd house-pricing-prediction
````

2. **Create and activate a virtual environment (optional but recommended) and install dependencies**

```bash
python -m venv venv
source venv/bin/activate   # For Mac/Linux
venv\Scripts\activate      # For Windows
```
or use uv
```
uv sync
```

## 📊 Dataset

Place your dataset in the `data/` directory with the name **`Housing.csv`**.
Make sure it contains at least the following columns:

* `price` (target)
* `area`
* `bedrooms`
* `bathrooms`
* `guestrooms`
* `basement`
* `parking`
* `furnishingstatus` or equivalent

---

## ▶️ Usage

Run the app with:

```bash
streamlit run app.py
```

Then open the URL shown in your terminal (usually `http://localhost:8501`).

---

## 🧮 Model Details

* **Model:** Linear Regression (`sklearn.linear_model.LinearRegression`)
* **Train/Test Split:** 75% train, 25% test (default `train_test_split` behavior)
* **Target Variable:** `price`

---

## 📌 Example Prediction

1. Select **bedrooms**, **area**, **parking**, and other features in the UI
2. Choose furniture type from:

   * `farnicher` → 2
   * `semi farnicher` → 1
   * `No farnicher` → 0
3. Click **Predict Price**
4. View the estimated price displayed in rupees.

---

## 📜 License

This project is open-source. You can modify and distribute it as per your needs.

---

## 💡 Future Improvements

* Improve model accuracy with feature scaling & preprocessing
* Add more ML algorithms for comparison
* Allow CSV file upload for batch predictions


