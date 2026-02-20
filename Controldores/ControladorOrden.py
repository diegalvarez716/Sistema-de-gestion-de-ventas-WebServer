from DDBB.Manager import DB
from DDBB.Tablas import Orden as OrdenDB, Producto as ProductoDB
from Modelos.Modelos import Orden
from sqlmodel import Session, select
from datetime import date, timedelta
from sqlalchemy import Date


class ControladorOrden():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()
        self.hoy = date.today()

    def crear(self, orden: Orden) -> bool:
        resultado = False
        try:
            ordenNueva = OrdenDB(
                Producto=orden.Producto,
                Cantidad=orden.Cantidad,
                FechaLlegada=orden.FechaLlegada,
                Recibida=orden.Recibida,
                Costo=orden.Costo
            )
            self.Session.add(ordenNueva)
            self.Session.commit()
            resultado = True
        except Exception as e:
            print("Error al crear orden nueva " + str(e))

        return resultado

    def obtener_por_temporalidad(self, temporalidad: int) -> list[Orden]:
        ordenes: list[Orden] = []
        fechaFinal: date | None = None

        try:
            if temporalidad == 1:
                fechaFinal = self.hoy - timedelta(weeks=1)
            elif temporalidad == 2:
                fechaFinal = self.hoy - timedelta(weeks=4.34524)
            elif temporalidad == 3:
                fechaFinal = self.hoy - timedelta(weeks=26.074)
            elif temporalidad == 4:
                fechaFinal = self.hoy - timedelta(weeks=52.1429)

            ordenesDB: list[OrdenDB] = list(
                self.Session.exec(
                    select(OrdenDB).where(OrdenDB.FechaLlegada >= fechaFinal, OrdenDB.FechaLlegada <= self.hoy)).all())

            for orden in ordenesDB:
                if not orden.Recibida:
                    pass
                ordenes.append(Orden(
                    ID=orden.ID,
                    Producto=orden.Producto,
                    Cantidad=orden.Cantidad,
                    FechaLlegada=orden.FechaLlegada,
                    Costo=orden.Costo,
                    Recibida=orden.Recibida
                ))
        except Exception as e:
            print("Error al consultar ordenes " + str(e))

        return ordenes

    def obtener_por_producto(self, producto: str = None) -> list[Orden]:
        resultado: list[Orden] = []
        if producto is None:
            try:
                ordenesDb = self.Session.exec(
                    select(OrdenDB).where(OrdenDB.Recibida == False)).all()

                print(ordenesDb)

                for ordenDb in ordenesDb:
                    orden = Orden(
                        ID=ordenDb.ID,
                        Producto=ordenDb.Producto,
                        Cantidad=ordenDb.Cantidad,
                        Costo=ordenDb.Costo,
                        Recibida=False
                    )
                    resultado.append(orden)
            except Exception as e:
                print("Error al cosultar ordenes por producto " + str(e))
        else:
            try:
                ordenes1DB = self.Session.exec(
                    select(OrdenDB).where(OrdenDB.Recibida == False)).all()

                ordenes2DB = []
                for ordendb in ordenes1DB:
                    productoDB = self.Session.exec(
                        select(ProductoDB).where(ProductoDB.Codigo == ordendb.Producto)).first()
                    if producto in productoDB.Nombre:
                        ordenes2DB.append(ordendb)

                for ordenDb in ordenes2DB:
                    orden = Orden(
                        ID=ordenDb.ID,
                        Producto=ordenDb.Producto,
                        Cantidad=ordenDb.Cantidad,
                        Costo=ordenDb.Costo,
                        Recibida=False
                    )
                    resultado.append(orden)
            except Exception as e:
                print("Error al cosultar ordenes por producto " + str(e))

        return resultado

    def actualizar(self, ID: int) -> bool:
        orden: OrdenDB | None = None
        try:
            orden = self.Session.exec(select(OrdenDB).where(OrdenDB.ID == ID and not OrdenDB.Recibida)).first()
            orden.Recibida = True
            orden.FechaLlegada = self.hoy

            producto = self.Session.exec(select(ProductoDB).where(ProductoDB.Codigo == orden.Producto)).first()

            unidadesNuevas = producto.Unidades + orden.Cantidad
            producto.Unidades = unidadesNuevas
            producto.Costo = orden.Costo

            self.Session.add(orden)
            self.Session.add(producto)
            self.Session.commit()
            self.Session.refresh(orden)
            self.Session.refresh(producto)

        except Exception as e:
            print("Error al actualizar orden" + str(e))
            return False

        if orden is None:
            return False

        return True
