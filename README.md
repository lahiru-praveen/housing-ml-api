# 🏠 House Price Prediction API

This project demonstrates the end-to-end development of a **machine learning–powered REST API** for predicting house prices using an open-source housing dataset. The solution includes **model training**, **API development**, **containerization with Docker**, and **API testing using Postman**.

The API is built using **FastAPI** and serves predictions from a trained machine learning model.

---

## 📌 Project Objectives

- Train a machine learning model using an open-source housing dataset  
- Build a REST API to accept feature inputs from users  
- Return house price predictions via the same API  
- Containerize the application using Docker  
- Test API endpoints using Postman  

---

## 🛠️ Technologies Used

- **Python 3.10**
- **Scikit-learn** (Machine Learning)
- **FastAPI** (REST API)
- **Uvicorn** (ASGI Server)
- **Docker** (Containerization)
- **Postman** (API Testing)

---

## 📂 Project Structure

```text
housing-ml-api/
│
├── app/
│   ├── main.py              # FastAPI application
│   └── model.py             # Model
│
├── house_price_model.pkl    # Trained ML model
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker configuration
└── README.md                # Project documentation
```


---

## 📊 Dataset

- Open-source **Housing Price Dataset**
- Includes both numerical and categorical features  
- Categorical features were encoded during model training  
- The trained model is saved as `house_price_model.pkl`

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/house-price-api.git
cd house-price-api
```

### 2️⃣ Run Using Docker (Recommended)

Build the Docker Image
```bash
docker build -t house-price-api .
```
Run the Container
```bash
docker run -p 8000:8000 house-price-api
```
The API will be available at:
```bash
http://127.0.0.1:8000
```

### 2️⃣ API Documentation (Swagger UI)

Open your browser and visit:
```bash
http://127.0.0.1:8000/docs
```

## 🔌 API Endpoint
POST /predict
Request Body (JSON)
```bash
{
  "area": 7420,
  "bedrooms": 4,
  "bathrooms": 2,
  "stories": 3,
  "parking": 2,
  "mainroad": "yes",
  "guestroom": "no",
  "basement": "no",
  "hotwaterheating": "no",
  "airconditioning": "yes",
  "prefarea": "yes",
  "furnishingstatus": "furnished"
}
```

## 🧪 API Testing with Postman
01. Open Postman
02. Set method to POST
03. URL:
```bash
http://127.0.0.1:8000/predict
```
04. Select Body → raw → JSON
05. Paste the sample JSON request
06. Send the request and view the prediction

## 📦 Model Details

- **Algorithm:** Random Forest Regressor
- **Framework:** Scikit-learn
- **Preprocessing:**
  - Categorical feature encoding
  - Feature scaling (if applicable)
- **Deployment:** Model is loaded at runtime inside the API

---

## 🎓 Academic Relevance

This project fulfills the requirements of:
- Machine Learning model development
- REST API implementation
- Model deployment using Docker
- Practical API testing

*Suitable for Deep Learning / Machine Learning coursework and assignments.*

---

## 👨‍💻 Author

**Lahiru Praveen** BSc (Hons) in Artificial Intelligence  
University of Moratuwa