import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
import joblib


def train_and_save_model():
    df = pd.read_csv("Housing.csv")

    X = df.drop("price", axis=1)
    y = df["price"]

    categorical_cols = ["mainroad", "guestroom", "basement",
                        "hotwaterheating", "airconditioning",
                        "prefarea", "furnishingstatus"]

    numeric_cols = X.columns.difference(categorical_cols)

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
        ]
    )

    model = Pipeline(steps=[
        ("preprocess", preprocessor),
        ("regressor", RandomForestRegressor())
    ])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model.fit(X_train, y_train)

    joblib.dump(model, "../house_price_model.pkl")
    print("Model trained and saved successfully!")


if __name__ == "__main__":
    train_and_save_model()
