import uvicorn
from fastapi import FastAPI
from Rutas.Categoria import router as routerCategoria
from Rutas.Cliente import router as routerCliente
from Rutas.Factura import router as routerFactura
from Rutas.Orden import router as routerOrden
from Rutas.Producto import router as routerProdcuto
from Rutas.Proveedor import router as routerProveedor
from Rutas.Trabajador import router as routerTrabajador
from Rutas.Usuario import router as routerUsuario
from DDBB.Manager import DB

app = FastAPI()
app.include_router(routerCategoria)
app.include_router(routerCliente)
app.include_router(routerFactura)
app.include_router(routerOrden)
app.include_router(routerProdcuto)
app.include_router(routerProveedor)
app.include_router(routerTrabajador)
app.include_router(routerUsuario)
db = DB()


@app.on_event("startup")
def on_startup():
    db.create_db_and_tables()

@app.get('/')
def root():
    return "Servidor Funcionando"


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
