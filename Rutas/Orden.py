from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Orden
from Controldores.ControladorOrden import ControladorOrden

router = APIRouter()
controlador = ControladorOrden()


@router.post("/Orden")
def crear(orden: Annotated[Orden, Body()]):
    resultado = controlador.crear(orden)

    if resultado:
        raise HTTPException(status_code=200, detail="Orden creada")

    raise HTTPException(status_code=500, detail="Orden no Creada")


@router.get("/Orden")
def obtener(temporalidad: Annotated[int, Query()] = None, producto: Annotated[str, Query()] = None):
    resultado:list[Orden]
    if temporalidad is not None:
        resultado = controlador.obtener_por_temporalidad(temporalidad)
    else:
        resultado = controlador.obtener_por_producto(producto)

    return resultado

@router.put("/Orden/{ID}")
def actualizar(ID:int):
    resultado:bool = controlador.actualizar(ID)

    if resultado:
        raise HTTPException(status_code=200, detail="Orden recibida")

    raise HTTPException(status_code=500, detail="Error al actualizar orden")