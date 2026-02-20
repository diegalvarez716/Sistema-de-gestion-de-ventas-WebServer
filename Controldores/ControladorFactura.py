from DDBB.Manager import DB
from DDBB.Tablas import Factura as FacturaDB, DetalleFactura as DetalleFacturaDB, Producto as ProductoDB
from Modelos.Modelos import Factura, DetalleFactura
from sqlmodel import Session, select
from datetime import date, timedelta


class ControladorFactura():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()
        self.hoy = date.today()

    def crear(self, factura: Factura) -> str | None:
        codigoFactura: str | None = None
        try:
            facturaNueva = FacturaDB(
                Fecha=self.hoy,
                Cliente=factura.Cliente,
                Monto=factura.Monto,
                Vendedor=factura.Vendedor,
            )
            self.Session.add(facturaNueva)
            self.Session.commit()
            codigoFactura = facturaNueva.ID

            for detalle in factura.Detalles:
                detalleFactura = DetalleFacturaDB(
                    Factura = codigoFactura,
                    Producto = detalle.Producto,
                    Cantidad = detalle.Cantidad
                )
                self.Session.add(detalleFactura)
                self.Session.commit()
        except Exception as e:
            print("Error al crear factura nueva "+ str(e))

        return codigoFactura

    def actualizar(self, id:int= None, metodo:str = None) -> bool:
        factura: FacturaDB | None = None

        try:
            factura = self.Session.exec(select(FacturaDB).where(FacturaDB.ID == id)).first()
        except Exception as e:
            print("Error al consultar factura "+ str(e))
            return False

        if factura is not None:
            try:
                factura.Pagada = True
                factura.Metodo = metodo
                self.Session.add(factura)
                self.Session.commit()
                self.Session.refresh(factura)
            except Exception as e:
                print("Error al actualizar estado de factura " + str(e))
                return False

            try:
                detalles = self.Session.exec(select(DetalleFacturaDB).
                                             where(DetalleFacturaDB.Factura == factura.ID)).all()

                for detalle in detalles:
                    producto = self.Session.exec(select(ProductoDB).
                                                 where(ProductoDB.Codigo == detalle.Producto)).first()
                    cantidadNueva = producto.Unidades - detalle.Cantidad

                    producto.Unidades = cantidadNueva

                    self.Session.add(producto)
                    self.Session.commit()
                    self.Session.refresh(producto)

            except Exception as e:
                print("Error al actualizar inventrio " + str(e))
                return False

            return True

        return False

    def obtener(self, temporlidad: int = None) -> list[Factura]:
        facturas:list[Factura] = []
        fechaFinal: date |None = None

        try:
            if temporlidad == 1:
                fechaFinal = self.hoy - timedelta(weeks=1)
            elif temporlidad == 2:
                fechaFinal = self.hoy - timedelta(weeks=4.34524)
            elif temporlidad == 3:
                fechaFinal = self.hoy - timedelta(weeks=26.074)
            elif temporlidad == 4:
                fechaFinal = self.hoy - timedelta(weeks=52.1429)

            facturasDB = self.Session.exec(select(FacturaDB).where
                                           (FacturaDB.Fecha >= fechaFinal, FacturaDB.Fecha <= self.hoy, FacturaDB.Pagada == True)).all()

            for factura in facturasDB:
                detallesDB = self.Session.exec(select(DetalleFacturaDB).where(DetalleFacturaDB.Factura == factura.ID)).all()
                detalles = []
                for detalle in detallesDB:
                    detalles.append(
                        DetalleFactura(
                            Producto = detalle.Producto,
                            Cantidad = detalle.Cantidad
                        )
                    )

                facturaModelo = Factura(
                    Cliente=factura.Cliente,
                    Detalles = detalles,
                    Monto=factura.Monto,
                    Vendedor=factura.Vendedor,
                    Metodo=factura.Metodo,
                    Pagada=factura.Pagada,
                )
                facturas.append(facturaModelo)
        except Exception as e:
            print("Error al cosultar facturas " + str(e))

        return facturas


