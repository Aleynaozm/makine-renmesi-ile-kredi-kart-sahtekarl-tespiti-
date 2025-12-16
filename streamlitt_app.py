import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Modeli yükle
with open("rf_model2.pkl", "rb") as file:
    model = pickle.load(file)

# Başlık
st.title("Kredi Kartı Dolandırıcılığı Tespiti")

# Kullanıcıdan işlem bilgilerini al
st.subheader("İşlem Bilgilerini Girin")

# Özelliklerinizi kullanıcıdan al
v17 = st.number_input("V17", value=0.0)
v14 = st.number_input("V14", value=0.0)
v12 = st.number_input("V12", value=0.0)
v10 = st.number_input("V10", value=0.0)
v16 = st.number_input("V16", value=0.0)
v3 = st.number_input("V3", value=0.0)

# Kullanıcıdan alınan özellikleri bir araya getirin
user_input = np.array([v17, v14, v12, v10, v16, v3]).reshape(1, -1)

# Tahmin yap
if st.button('Tahmin Et'):
    prediction = model.predict(user_input)
    if prediction == 0:
        st.write("Sonuç: Bu işlem normal.")
    else:
        st.write("Sonuç: Bu işlem sahtekarlık olabilir.")
