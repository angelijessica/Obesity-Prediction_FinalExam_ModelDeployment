#Frontend dari aplikasi
#Library request untuk mengirim permintaan https
import streamlit as st
import requests

st.title("Obesity Prediction App")

st.write("Put in the information to predict obesity level:")

gender = st.radio("Gender", ['Male', 'Female'])
family_history = st.radio("Family History with Overweight", ['Yes', 'No'])
favc = st.radio("Frequently Consume High Caloric Food (FAVC)", ['Yes', 'No'])
smoke = st.radio("Smoke", ['Yes', 'No'])
scc = st.radio("Monitor Calorie Consumption (SCC)", ['Yes', 'No'])
caec = st.selectbox("CAEC (Eating Between Meals)", ['Sometimes', 'Frequently', 'Always', 'No'])
calc = st.selectbox("CALC (Alcohol Consumption)", ['Sometimes', 'Frequently', 'No'])
mtrans = st.selectbox("Main Transportation", ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])

Age = st.slider("Age", 15, 65, 25)
Height = st.number_input("Height (Meters)", min_value=1.40, max_value=2.00, value=1.7)
Weight = st.number_input("Weight (KG)", min_value=35.0, max_value=165.0, value=70.0)
FCVC = st.slider("Vegetable Consumption Frequency (1-3)", 1.0, 3.0, 2.0)
NCP = st.slider("Number of Meals", 1.0, 4.0, 3.0)
CH2O = st.slider("Water Intake (1-3)", 1.0, 3.0, 2.0)
FAF = st.slider("Physical Activity Frequency (0-3)", 0.0, 3.0, 1.0)
TUE = st.slider("Technology Use (0-3)", 0.0, 3.0, 1.0)

#Encoding binary data, male dan yes = 1, sebaliknya 0
def binary(val): return 1 if val in ['yes', 'Male'] else 0
#onehotencoding utk fitur kategorikal seperti caec, mtrans
def one_hot_encode(value, options):
    return [1 if value == opt else 0 for opt in options]

#Buat dictionary payload (input user) utk dikirim ke fastAPI dlm json
payload = {
    "Age": Age,
    "Height": Height,
    "Weight": Weight,
    "FCVC": FCVC,
    "NCP": NCP,
    "CH2O": CH2O,
    "FAF": FAF,
    "TUE": TUE,
    "Gender": binary(gender),
    "family_history_with_overweight": binary(family_history),
    "FAVC": binary(favc),
    "SMOKE": binary(smoke),
    "SCC": binary(scc),
    "CAEC_Sometimes": one_hot_encode(caec, ['Sometimes', 'Frequently', 'Always', 'no'])[0],
    "CAEC_Frequently": one_hot_encode(caec, ['Sometimes', 'Frequently', 'Always', 'no'])[1],
    "CAEC_Always": one_hot_encode(caec, ['Sometimes', 'Frequently', 'Always', 'no'])[2],
    "CAEC_no": one_hot_encode(caec, ['Sometimes', 'Frequently', 'Always', 'no'])[3],
    "CALC_Sometimes": one_hot_encode(calc, ['Sometimes', 'Frequently', 'no'])[0],
    "CALC_Frequently": one_hot_encode(calc, ['Sometimes', 'Frequently', 'no'])[1],
    "CALC_no": one_hot_encode(calc, ['Sometimes', 'Frequently', 'no'])[2],
    "MTRANS_Automobile": one_hot_encode(mtrans, ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])[0],
    "MTRANS_Bike": one_hot_encode(mtrans, ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])[1],
    "MTRANS_Motorbike": one_hot_encode(mtrans, ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])[2],
    "MTRANS_Public_Transportation": one_hot_encode(mtrans, ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])[3],
    "MTRANS_Walking": one_hot_encode(mtrans, ['Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking'])[4]
}

#Model mengeluarkan hasil prediksi dalam angka, dictionary ini utk merubah angka tersebut jadi label
obesity_labels = {
    0: 'Insufficient_Weight',
    1: 'Normal_Weight',
    2: 'Overweight_Level_I',
    3: 'Overweight_Level_II',
    4: 'Obesity_Type_I',
    5: 'Obesity_Type_II',
    6: 'Obesity_Type_III'
}

#Saat klik tombol predik, data payload dikirim ke API backend dengan POST method
if st.button("Predict"):
    response = requests.post("http://localhost:8000/predict", json=payload)
    #Kalau backend bisa respons, hasil predik ditampilkan ke user
    if response.status_code == 200:
        prediction = response.json()["prediction"]
        label = obesity_labels.get(prediction, "Unknown")
        st.success(f"Predicted Obesity Class: {label} (class {prediction})")
    #Pesan error jika gagal
    else:
        st.error("Prediction failed. Please check backend.")