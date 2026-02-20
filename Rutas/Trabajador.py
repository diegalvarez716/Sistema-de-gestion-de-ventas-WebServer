from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Trabajador
from Controldores.ControladorTrabajador import ControladorTrabajador

router = APIRouter()
controlador = ControladorTrabajador()


@router.post("/Trabajador")
def crear(trabajador: Annotated[Trabajador, Body()]):
    resultado = controlador.crear(trabajador)
    if resultado:
        raise HTTPException(status_code=200, detail="Trabajador Creado")

    raise HTTPException(status_code=500, detail="Tranajador no creado")


@router.get("/Trabajador")
def obtener(cedula: Annotated[str, Query()] = None):
    resultado: list[Trabajador]
    if cedula is None:
        resultado = controlador.obtener()
    else:
        resultado = controlador.obtener(cedula)

    return resultado

@router.put("/Trabajador")
def actualizar(trabajador: Annotated[Trabajador, Body()]):
    resultado = controlador.actualizar(trabajador)

    if resultado:
        raise HTTPException(status_code=200, detail="Trabajador Actualizado")

    raise HTTPException(status_code=500, detail="Trabajador no Actualizado")

@router.delete("/Trabajador/{cedula}")
def eliminar(cedula:str):
    resultado = controlador.eliminar(cedula)

    if resultado:
        raise HTTPException(status_code=200, detail="Trabajador eliminado")

    raise HTTPException(status_code=500, detail="Trabajador no eliminado")