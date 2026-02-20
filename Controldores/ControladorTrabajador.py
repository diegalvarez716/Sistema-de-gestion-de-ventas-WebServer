from DDBB.Manager import DB
from DDBB.Tablas import Trabajador as TrabajadorDB
from Modelos.Modelos import Trabajador
from sqlmodel import Session, select


class ControladorTrabajador():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()

    def crear(self, trabajador: Trabajador)-> bool:
        try:
            trabajadorNuevo: TrabajadorDB = TrabajadorDB(
                Nombre = trabajador.Nombre,
                Apellido = trabajador.Apellido,
                Cedula = trabajador.Cedula,
                NumeroContacto  = trabajador.NumeroContacto,
                CorreoContacto = trabajador.CorreoContacto
            )
            self.Session.add(trabajadorNuevo)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al crear nuevo trabajador "+ str(e))
        return False

    def obtener(self, cedula:str = None) -> list[Trabajador]:
        resultado:list[Trabajador] = []
        if cedula is None:
            try:
                trabajadores = self.Session.exec(select(TrabajadorDB)).all()
                for trabajador in trabajadores:
                    resultado.append(
                        Trabajador(
                            Nombre=trabajador.Nombre,
                            Apellido=trabajador.Apellido,
                            Cedula=trabajador.Cedula,
                            NumeroContacto=trabajador.NumeroContacto,
                            CorreoContacto=trabajador.CorreoContacto
                        )
                    )

            except Exception as e:
                print("error al consutar trabajadores " + str(e))
        else:
            try:
                trabajador = self.Session.exec(select(TrabajadorDB).where(TrabajadorDB.Cedula == cedula)).first()
                resultado.append(
                    Trabajador(
                        Nombre=trabajador.Nombre,
                        Apellido=trabajador.Apellido,
                        Cedula=trabajador.Cedula,
                        NumeroContacto=trabajador.NumeroContacto,
                        CorreoContacto=trabajador.CorreoContacto
                    )
                )
            except Exception as e:
                print(f"error al cosultar trabajador {cedula} "+ str(e))

        return resultado

    def eliminar(self, cedula:str)->bool:
        try:
            trabajador = self.Session.exec(select(TrabajadorDB).where(TrabajadorDB.Cedula == cedula)).first()
            self.Session.delete(trabajador)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al eliminar trabajador " + str(e))

        return False

    def actualizar(self, trabajador:Trabajador) -> bool:
        try:
            resultado: TrabajadorDB = self.Session.exec(select(TrabajadorDB).where(TrabajadorDB.Cedula == trabajador.Cedula)).first()

            for clave, valor in trabajador.model_dump().items():
                setattr(resultado, clave, valor)

            self.Session.commit()
            self.Session.refresh(resultado)
            return True

        except Exception as e:
            print("Error al actualizar trabajador "+ str(e))

        return False