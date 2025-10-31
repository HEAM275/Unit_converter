from fastapi import FastAPI,Request,HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from typing import Union
from pydantic import BaseModel
from pathlib import Path

from .service import converter as convertidor

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory= BASE_DIR / "template")

app = FastAPI()

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ConversionRequest(BaseModel):
    valor: float
    unidad_origen: str
    unidad_destino: str
    tipo: str

ICONOS = {
    "longitud": "📏",
    "peso": "⚖️",
    "temperatura": "🌡️",
    "velocidad": "🚀"  #  "🚗", "💨",
}

UNIDADES = {
    "longitud": list(convertidor.Converter_Factor["Lengths_Choices"].keys()),
    "peso":list(convertidor.Converter_Factor["Weights_Choices"].keys()),
    "temperatura": ["Celsius","Fahrenheit","Kelvin"],
    "velocidad": list(convertidor.Converter_Factor["Speed_Choices"].keys())
}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html",{
        "request": request,
        "tipos": ["longitud","peso","temperatura","velocidad"],
        "unidades":UNIDADES,
        "ICONOS":ICONOS
    })


@app.post("/convertir")
def convertir(request: ConversionRequest):
    tipo = request.tipo.lower()
    if tipo == "longitud":
        resultado = convertidor.convertir_lengths(request.valor, request.unidad_origen, request.unidad_destino)
    elif tipo == "temperatura":
        resultado = convertidor.converter_temperature(request.valor, request.unidad_origen, request.unidad_destino)
    elif tipo == "peso":
        resultado = convertidor.convertir_weight(request.valor, request.unidad_origen, request.unidad_destino)
    elif tipo == "velocidad":
        resultado = convertidor.convertir_speed(request.valor, request.unidad_origen, request.unidad_destino)
    else:
        raise HTTPException(status_code=400, detail="Tipo de conversión no soportado.")
    
    return {
        "valor_original": request.valor,
        "unidad_origen": request.unidad_origen,
        "unidad_destino": request.unidad_destino,
        "tipo": request.tipo,
        "resultado": round(resultado, 6)
    }