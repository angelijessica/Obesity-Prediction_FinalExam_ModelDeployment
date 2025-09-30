'''
FastAPI: membangun API
Pydantic: validasi data input
Pickle: muat model 
'''
from fastapi import FastAPI, Request
from pydantic import BaseModel
import pickle
import numpy as np

#Load model
with open("XGB_class.pkl", "rb") as f:
    model = pickle.load(f)

#Initialize FastAPI app
app = FastAPI()

#Initialize InputData, menjelaskan struktur data type yang dikirim ke API
class InputData(BaseModel):
    Age: float
    Height: float
    Weight: float
    FCVC: float
    NCP: float
    CH2O: float
    FAF: float
    TUE: float
    Gender: int
    family_history_with_overweight: int
    FAVC: int
    SMOKE: int
    SCC: int

    CAEC_Sometimes: int
    CAEC_Frequently: int
    CAEC_Always: int
    CAEC_no: int
    CALC_Sometimes: int
    CALC_Frequently: int
    CALC_no: int
    MTRANS_Automobile: int
    MTRANS_Bike: int
    MTRANS_Motorbike: int
    MTRANS_Public_Transportation: int
    MTRANS_Walking: int

#Endpoint prediksi dengan POST, kirim data dr client-server
@app.post("/predict")
async def predict(data: InputData):
    #Data JSON frontend dirubah ke format numpy array dan dikirim ke model
    #JSON = JavaScript Object Notation, format standar untuk pertukaran data antara client dan server di aplikasi web
    input_arr = np.array([list(data.dict().values())])
    prediction = model.predict(input_arr)[0]
    #API backend return dlm bentuk JSON, misal int 4 = obsesity type 1
    return {"prediction": int(prediction)}