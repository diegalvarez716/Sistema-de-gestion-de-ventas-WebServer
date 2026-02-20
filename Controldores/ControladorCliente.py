from DDBB.Manager import DB
from DDBB.Tablas import Cliente as ClienteDB
from Modelos.Modelos import Cliente
from sqlmodel import Session, select
from datetime import date, timedelta


class ControladorCliente():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()

    def crear(self, cliente: Cliente) -> bool:
        try:
            clienteNuevo = ClienteDB(
                Nombre=cliente.Nombre,
                Apellido=cliente.Apellido,
                Nacionalidad=cliente.Nacionalidad,
                Identificacion=cliente.Identificacion,
                MontoHistorico = cliente.MontoHistorico
            )
            self.Session.add(clienteNuevo)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al registrar cliente" + str(e))
        return False

    def consultar_por_identificacion(self, identificacion: str = None) -> list[Cliente]:
        resultado: list[Cliente] = []

        if identificacion is None:
            try:
                clientes: list[ClienteDB] | None = self.Session.exec(select(ClienteDB)).all()
                for cliente in clientes:
                    resultado.append(
                        Cliente(
                            Nombre = cliente.Nombre,
                            Apellido = cliente.Apellido,
                            Nacionalidad = cliente.Nacionalidad,
                            Identificacion = cliente.Identificacion,
                            MontoHistorico = cliente.MontoHistorico
                        )
                    )
            except Exception as e:
                print("Error al consultar clientes "+ str(e))
        else:
            try:
                cliente: ClienteDB = self.Session.exec(
                    select(ClienteDB).where(ClienteDB.Identificacion == identificacion)).first()

                resultado.append(Cliente(
                        Nombre=cliente.Nombre,
                        Apellido=cliente.Apellido,
                        Nacionalidad=cliente.Nacionalidad,
                        Identificacion=cliente.Identificacion,
                        MontoHistorico=cliente.MontoHistorico
                ))
            except Exception as e:
                print("Error al consultar cliente" + str(e))
        return resultado

    def cosultar_por_nombre(self, Nombre: str, Apellido: str) -> list[Cliente]:
        resultado: list[Cliente] = []
        try:
            clientes: list[ClienteDB] = self.Session.exec(
                select(ClienteDB).where(ClienteDB.Nombre == Nombre and ClienteDB.Apellido == Apellido)).all()

            for cliente in clientes:
                resultado.append(
                    Cliente(
                        Nombre=cliente.Nombre,
                        Apellido=cliente.Apellido,
                        Nacionalidad=cliente.Nacionalidad,
                        Identificacion=cliente.Identificacion,
                        MontoHistorico=cliente.MontoHistorico
                    )
                )

        except Exception as e:
            print("Error al consultar clientes" + str(e))

        return resultado

    def actualizar(self, indentificacion: str, monto:float)-> bool:
        try:
            cliente : ClienteDB = self.Session.exec(select(ClienteDB).where(ClienteDB.Identificacion == indentificacion)).first()
            cliente.MontoHistorico += monto
            self.Session.commit()
            self.Session.refresh(cliente)
            return True
        except Exception as e:
            print("Error al actualizar monto historico "+str(e))

        return False
