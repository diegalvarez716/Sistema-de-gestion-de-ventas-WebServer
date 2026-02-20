from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import date
from sqlalchemy import Date


class CategoriaProducto(SQLModel, table= True):
    __tablename__ = "categoriaproducto"
    Nombre:str = Field(primary_key=True)

class Proveedor(SQLModel, table= True):
    __tablename__ = "proveedor"
    Nombre: str
    Apellido: str
    Cedula:str = Field(primary_key=True, index=True)
    NumeroContacto:str
    CorreoContacto:str
    Empresa: str

class Producto(SQLModel, table= True):
    __tablename__ = "producto"
    Nombre: str
    Categoria: str = Field(foreign_key="categoriaproducto.Nombre")
    Ganancia: float
    Costo: float
    Proveedor: str = Field(foreign_key="proveedor.Cedula")
    Codigo: str = Field(primary_key=True, index=True)
    LimiteExistencia: int
    Unidades:int
    Imagen:Optional[bytes] = Field(default=None, nullable=True)


class Cliente(SQLModel, table= True):
    __tablename__ = "cliente"
    Nombre: str
    Apellido: str
    Nacionalidad: str
    Identificacion:str = Field(primary_key=True, index=True)
    MontoHistorico: Optional[float] = Field(default=0)

class Trabajador(SQLModel, table= True):
    __tablename__ = "trabajador"
    Nombre:str
    Apellido:str
    Cedula:str = Field(primary_key=True, index=True)
    NumeroContacto:str
    CorreoContacto:str

class Factura(SQLModel, table= True):
    __tablename__ = "factura"
    ID: Optional[int] = Field(default=None ,primary_key=True, index=True)
    Fecha: date = Field(sa_type=Date)
    Cliente:str  = Field(foreign_key="cliente.Identificacion")
    Monto:float
    Vendedor:str = Field(foreign_key="trabajador.Cedula")
    Metodo: Optional[str] = Field(default=None)
    Pagada: bool = Field(default=False)

class DetalleFactura(SQLModel, table = True):
    __tablename__ = "detallefactura"
    ID: Optional[int] = Field(primary_key=True, default=None)
    Factura:int = Field(foreign_key="factura.ID")
    Producto: str = Field(foreign_key="producto.Codigo")
    Cantidad: int

class Orden(SQLModel, table= True):
    __tablename__ = "orden"
    ID: Optional[int]= Field(primary_key= True, index= True,)
    Producto:str = Field(foreign_key="producto.Codigo")
    Cantidad:int
    FechaLlegada:date = Field(sa_type=Date, default=None, nullable=True)
    Costo:float
    Recibida:Optional[bool] = Field(default=False)

class Usuario(SQLModel, table= True):
    __tablename__ = "usuario"
    Username: str = Field(primary_key=True)
    Contraseña: str
    Rol : str
    Trabajador: Optional[str] = Field(foreign_key="trabajador.Cedula")


