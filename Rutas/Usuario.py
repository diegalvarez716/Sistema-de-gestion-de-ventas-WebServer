from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Usuario
from Controldores.ControladorUsuario import ControladorUsuario

router = APIRouter()
controlador = ControladorUsuario()

@router.post("/Usuario")
def crear(codigo:Annotated[str, Body()], usuario:Annotated[Usuario, Body()]):
    resultado = controlador.crear(usuario, codigo)

    if resultado:
        raise HTTPException(status_code=200, detail="Usuario creado")
    raise HTTPException(status_code=500, detail="Usuario no creado")

@router.get("/Usuario/{username}")
def obtener(username:str):
    resultado = controlador.obterner(username)

    return resultado
