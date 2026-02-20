from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Cliente
from Controldores.ControladorCliente import ControladorCliente

router = APIRouter()
controlador = ControladorCliente()

@router.post("/Cliente")
def crear(cliente:Annotated[Cliente, Body()]):
    resultado = controlador.crear(cliente)

    if resultado:
        raise HTTPException(status_code=200, detail="Cliente Creado")
    raise HTTPException(status_code=500, detail="Cliente No Creado")

@router.get("/Cliente")
def obtener(id:Annotated[str, Query()] = None, nombre: Annotated[str, Query()]= None, apellido:Annotated[str, Query()] = None):
    resultado: list[Cliente] = []

    if id is None and nombre is None and apellido is None:
        resultado = controlador.consultar_por_identificacion()
    elif id is not None:
        resultado = controlador.consultar_por_identificacion(id)
    elif nombre is not None and apellido is not None:
        resultado = controlador.cosultar_por_nombre(nombre, apellido)

    return resultado

@router.patch("/Cliente/{id}/{monto}")
def actualizar(id:str, monto:float):
    resultado = controlador.actualizar(id, monto)

    if resultado:
        raise HTTPException(status_code=200, detail="Monto de cliente actualizado")
    raise HTTPException(status_code=500, detail="Monto de cliente no actualizado")