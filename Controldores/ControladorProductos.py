from datetime import date

from DDBB.Manager import DB
from DDBB.Tablas import Producto as ProductoDB
from Modelos.Modelos import Producto, Orden
from sqlmodel import Session, select
import base64
from Controldores.ControladorOrden import ControladorOrden


class ControladorProductos():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()
        self.ControladorOrden = ControladorOrden()
        self.hoy = date.today()

    async def crear(self, producto: Producto) -> bool:
        try:
            productoNuevo = ProductoDB(Nombre=producto.Nombre,
                                       Categoria=producto.Categoria,
                                       Ganancia=producto.Ganancia,
                                       Costo=producto.Costo,
                                       Proveedor=producto.Proveedor,
                                       Codigo=producto.Codigo,
                                       LimiteExistencia=producto.LimiteExistencia,
                                       Unidades=producto.Unidades,
                                       )
            if producto.Imagen is not None:
                productoNuevo.Imagen = base64.b64decode(producto.Imagen)

            self.Session.add(productoNuevo)
            self.Session.commit()

            self.ControladorOrden.crear(
                Orden(
                    Producto=producto.Codigo,
                    Cantidad=producto.Unidades,
                    FechaLlegada=self.hoy,
                    Costo=producto.Costo,
                    Recibida=True
                )
            )

            return True
        except Exception as e:
            print("Problemas al crear nuevo registro de producto " + str(e))

        return False

    async def obtener_por_codigo(self, codigo: str = None) -> list[Producto]:
        resultado: list[Producto] = []
        if codigo is None:
            try:
                Productos = self.Session.exec(select(ProductoDB)).all()
                for producto in Productos:
                    productoModelo = Producto(
                        Nombre=producto.Nombre,
                        Categoria=producto.Categoria,
                        Ganancia=producto.Ganancia,
                        Costo=producto.Costo,
                        Proveedor=producto.Proveedor,
                        Codigo=producto.Codigo,
                        LimiteExistencia=producto.LimiteExistencia,
                        Unidades=producto.Unidades
                    )
                    if producto.Imagen is not None:
                        productoModelo.Imagen = base64.b64encode(producto.Imagen)

                    resultado.append(productoModelo)
            except Exception as e:
                print("Error al buscar productos " + str(e))
        else:
            try:
                producto = self.Session.exec(select(ProductoDB).where(ProductoDB.Codigo == codigo)).first()
                productoModelo = Producto(
                    Nombre=producto.Nombre,
                    Categoria=producto.Categoria,
                    Ganancia=producto.Ganancia,
                    Costo=producto.Costo,
                    Proveedor=producto.Proveedor,
                    Codigo=producto.Codigo,
                    LimiteExistencia=producto.LimiteExistencia,
                    Unidades=producto.Unidades
                )
                if producto.Imagen is not None:
                    productoModelo.Imagen = base64.b64encode(producto.Imagen)

                resultado.append(productoModelo)
            except Exception as e:
                print("error al buscar producto " + str(e))

        return resultado

    async def obtener_por_categoria(self, categoria: str) -> list[Producto]:
        resultado: list[Producto] = []
        try:
            Productos = self.Session.exec(select(ProductoDB).where(ProductoDB.Categoria == categoria)).all()
            for producto in Productos:
                productoModelo = Producto(
                    Nombre=producto.Nombre,
                    Categoria=producto.Categoria,
                    Ganancia=producto.Ganancia,
                    Costo=producto.Costo,
                    Proveedor=producto.Proveedor,
                    Codigo=producto.Codigo,
                    LimiteExistencia=producto.LimiteExistencia,
                    Unidades=producto.Unidades
                )
                if producto.Imagen is not None:
                    productoModelo.Imagen = base64.b64encode(producto.Imagen)

                resultado.append(productoModelo)
        except Exception as e:
            print("error al buscar productos " + str(e))

        return resultado

    async def actualizar(self, producto: Producto) -> bool:
        resultado: ProductoDB

        try:
            resultado = self.Session.exec(select(ProductoDB).where
                                          (ProductoDB.Codigo == producto.Codigo)).first()
        except Exception as e:
            print("Error al consultar producto " + str(e))
            return False

        for clave, valor in producto.model_dump().items():
            setattr(resultado, clave, valor)

        try:
            self.Session.commit()
            self.Session.refresh(resultado)
            return True
        except Exception as e:
            print("Error al actualizar registro " + str(e))

        return False

    async def eliminar(self, codigo: str) -> bool:
        resultado: ProductoDB

        try:
            resultado = self.Session.exec(select(ProductoDB).where(ProductoDB.Codigo == codigo)).first()
        except Exception as e:
            print("Error al consultar producto " + str(e))
            return False

        try:
            self.Session.delete(resultado)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al eliminar producto " + str(e))

        return False
