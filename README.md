# 🐶🐱 Cats and Dogs Image Classification using CNN

This project is a **Deep Learning-based Image Classification** app that distinguishes between **Cats** and **Dogs** using a **Convolutional Neural Network (CNN)** built with **TensorFlow and Keras**.  
It also includes a **Streamlit web app** for interactive image prediction.

---

## 🚀 Features
- CNN model trained on **Microsoft’s Cats vs Dogs dataset**  
- Uses **ImageDataGenerator** for data augmentation  
- Visualizes training **accuracy and loss curves**  
- Simple **Streamlit interface** for image upload and prediction  
- Classifies images in real-time as **Cat 🐱 or Dog 🐶**

---

## 🧠 Model Architecture
Input (128x128x3)
↓
Conv2D → BatchNorm → MaxPooling
↓
Conv2D → BatchNorm → MaxPooling
↓
Conv2D → BatchNorm → MaxPooling
↓
Flatten → Dense(128, ReLU) → Dropout(0.5)
↓
Output Dense(1, Sigmoid)




---

## 📂 Project Structure

CatsAndDogsClassification/
│
├── train_model.py # Training script (CNN)

├── app.py # Streamlit app for prediction

├── model.h5 # Saved trained model

├── requirements.txt # Required dependencies

├── README.md # Project documentation

└── /PetImages # Dataset (Cats and Dogs folders)



---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Divyasnj/CatsandDogsClassification.git
cd CatsandDogsClassification


python -m venv venv
venv\Scripts\activate   # (Windows)
# or
source venv/bin/activate   # (Mac/Linux)


streamlit run app.py


🧰 Technologies Used

Python 🐍

TensorFlow / Keras

NumPy & Pandas

Matplotlib

Streamlit

Scikit-learn

Pillow (PIL)

