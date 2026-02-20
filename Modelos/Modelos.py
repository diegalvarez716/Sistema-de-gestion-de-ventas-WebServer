from typing import Optional

from pydantic import BaseModel
from datetime import date

class Producto(BaseModel):
    Nombre: str
    Categoria: str
    Ganancia: float
    Costo: float
    Proveedor: str
    Codigo: str
    LimiteExistencia: int
    Unidades:int
    Imagen:Optional[str] = None

class Cliente(BaseModel):
    Nombre: str
    Apellido: str
    Nacionalidad: str
    Identificacion:str
    MontoHistorico : float = 0

class DetalleFactura(BaseModel):
    Producto: str
    Cantidad: int

class Factura(BaseModel):
    Cliente:str
    Detalles: list[DetalleFactura]
    Monto:float
    Vendedor:str
    Metodo: Optional[str] = None
    Pagada:bool = False

class Trabajador(BaseModel):
    Nombre:str
    Apellido:str
    Cedula:str
    NumeroContacto:str
    CorreoContacto:str

class Proveedor(BaseModel):
    Nombre: str
    Apellido: str
    Cedula:str
    NumeroContacto:str
    CorreoContacto:str
    Empresa:str
class Orden(BaseModel):
    ID: Optional[int] = None
    Producto:str
    Cantidad:int
    FechaLlegada: Optional[date] = None
    Costo:float
    Recibida:Optional[bool] = False

class Usuario(BaseModel):
    Username: str
    Contraseña: str
    Rol: str
    Trabajador:str