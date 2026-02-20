from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Proveedor
from Controldores.ControladorProveedor import ControladorProveedor

router = APIRouter()
controlador = ControladorProveedor()


@router.get("/Proveedor")
def obtener(Nombre: str = None, Apellido:str = None, cedula:str = None):

    resultado: list[Proveedor] = []

    if Nombre is not None and Apellido is not None:
        resultado = controlador.obtener_por_nombre(Nombre, Apellido)
    else:
        resultado = controlador.obtener_por_cedula(cedula)

    return resultado

@router.post("/Proveedor")
def crear(proveedor: Annotated[Proveedor, Body()]):
    resultado: bool = controlador.crear(proveedor)

    if resultado:
        raise HTTPException(status_code=200, detail="Proveedor Registrado")

    raise HTTPException(status_code=500, detail="Proveedor no registrado")

@router.put("/Proveedor")
def actualizar(proveedor:Annotated[Proveedor, Body()]):
    resultado :bool = controlador.actualizar(proveedor)

    if resultado:
        raise HTTPException(status_code=200, detail="Proveedor Actualizado")

    raise HTTPException(status_code=500, detail="Proveedor No Actualizado")

@router.delete("/Proveedor/{cedula}")
def eliminar(cedula:str):
    resultado :bool = controlador.eliminar(cedula)

    if resultado:
        raise HTTPException(status_code=200, detail="Proveedor eliminado")

    raise HTTPException(status_code=500, detail="Proveedor no eliminado")