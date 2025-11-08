import streamlit as st
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
from PIL import Image

# Load trained model
model = tf.keras.models.load_model("cat_dog_classifier.h5")

st.title("🐶🐱 Cat vs Dog Classifier")
st.write("Upload an image to find out whether it’s a cat or a dog!")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_container_width=True)
    st.write("Classifying...")

    img = img.resize((128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    pred = model.predict(img_array)[0][0]
    label = "🐶 Dog" if pred > 0.5 else "🐱 Cat"

    st.markdown(f"### Prediction: {label}")
