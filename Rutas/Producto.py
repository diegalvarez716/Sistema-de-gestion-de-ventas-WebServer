from fastapi import APIRouter, HTTPException, Query, Body
from typing import Annotated
from Modelos.Modelos import Producto
from Controldores.ControladorProductos import ControladorProductos

router = APIRouter()
controlador = ControladorProductos()

@router.post("/Producto")
async def crear(producto: Annotated[Producto, Body()]):
    resultado = await controlador.crear(producto)

    if resultado:
        raise HTTPException(status_code=200, detail="Producto Creado")

    raise HTTPException(status_code=500, detail="Producto no Creado")

@router.get("/Producto")
async def obtener(codigo: Annotated[str, Query()] = None, categoria: Annotated[str, Query()] = None):
    resultado:list[Producto]

    if categoria is not None:
        resultado = await controlador.obtener_por_categoria(categoria)
    else:
        resultado = await controlador.obtener_por_codigo(codigo)

    return resultado

@router.put("/Producto")
async def actualizar(producto: Annotated[Producto, Body()]):
    resultado = await controlador.actualizar(producto)

    if resultado:
        raise HTTPException(status_code=200, detail="Producto Actualizado")

    raise HTTPException(status_code=500, detail="Error al actualizar producto")

@router.delete("/Producto/{codigo}")
async def eliminar(codigo:str = None):
    if codigo is None:
        raise HTTPException(status_code=400, detail="Codigo de producto no proveeido")

    resultado = await controlador.eliminar(codigo)

    if resultado:
        raise HTTPException(status_code=200, detail="Producto eliminado Correctamente")

    raise HTTPException(status_code=500, detail="Producto no eliminado Correctamente")