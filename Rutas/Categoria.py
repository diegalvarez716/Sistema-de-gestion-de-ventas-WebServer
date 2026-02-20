from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Controldores.ControladorCategoria import ControladorCategoria

router = APIRouter()
controlador = ControladorCategoria()

@router.post("/Categoria/{categoria}")
def crear(categoria:str):
    resultado = controlador.crear(categoria)

    if resultado:
        raise HTTPException(status_code=200, detail="Categoria Creada")

    raise HTTPException(status_code=500, detail="Categoria no creada")

@router.get("/Categoria")
def obtener():
    resultado: list[str] = controlador.obtener()

    return resultado