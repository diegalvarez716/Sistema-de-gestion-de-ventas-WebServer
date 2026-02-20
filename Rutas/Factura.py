from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Factura
from Controldores.ControladorFactura import ControladorFactura
from datetime import date

router = APIRouter()
controlador = ControladorFactura()


@router.post("/Factura")
def crear(factura: Annotated[Factura, Body()]):
    codigoFactura: str | None = controlador.crear(factura)

    if codigoFactura is not None:
        return codigoFactura

    raise HTTPException(status_code=500, detail="Error al crear nueva factura")


@router.patch("/Factura/{id}/{Metodo}")
def actualizar(id: int = None,Metodo:str =None):
    if id is None:
        raise HTTPException(status_code=400, detail="Debe pasar codigo de factura")

    resultado: bool = controlador.actualizar(id, Metodo)

    if resultado:
        raise HTTPException(status_code=200, detail="Factura Pagada")

    raise HTTPException(status_code=500, detail="Error al acutalizar estado de factura")


@router.get("/Factura/{temporalidad}")
def obtener(temporalidad: int = None):

    if temporalidad is None:
        raise HTTPException(status_code=400, detail="Debe establecer rango de tiempo")

    resultado = controlador.obtener(temporalidad)

    return resultado
