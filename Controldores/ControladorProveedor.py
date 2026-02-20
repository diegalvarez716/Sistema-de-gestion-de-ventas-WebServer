from DDBB.Manager import DB
from DDBB.Tablas import Proveedor as ProveedorDB
from Modelos.Modelos import Proveedor
from sqlmodel import select

class ControladorProveedor():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()

    def obtener_por_nombre(self, Nombre:str, Apellido:str) -> list[Proveedor]:
        resultado: list[Proveedor] = []

        try:
            proveedores = self.Session.exec(select(ProveedorDB).
                                            where
                                            (ProveedorDB.Nombre == Nombre and ProveedorDB.Apellido == Apellido)).all()

            for proveedor in proveedores:
                resultado.append(
                    Proveedor(
                        Nombre= proveedor.Nombre,
                        Apellido=proveedor.Apellido,
                        Cedula=proveedor.Cedula,
                        NumeroContacto=proveedor.NumeroContacto,
                        CorreoContacto=proveedor.CorreoContacto,
                        Empresa=proveedor.Empresa
                    )
                )

        except Exception as e:
            print("Error al cosultar proveedores " + str(e))

        return resultado

    def obtener_por_cedula(self, cedula:str = None) -> list[Proveedor]:
        resultado: list[Proveedor] = []

        if cedula is None:
            try:
                proveedores = self.Session.exec(select(ProveedorDB)).all()
                for proveedor in proveedores:
                    resultado.append(
                        Proveedor(
                            Nombre=proveedor.Nombre,
                            Apellido=proveedor.Apellido,
                            Cedula=proveedor.Cedula,
                            NumeroContacto=proveedor.NumeroContacto,
                            CorreoContacto=proveedor.CorreoContacto,
                            Empresa=proveedor.Empresa
                        )
                    )

            except Exception as e:
                print("Error al cosultar proveedor por cedula " + str(e))
        else:
            try:
                proveedor = self.Session.exec(select(ProveedorDB).
                                               where
                                               (ProveedorDB.Cedula == cedula)).first()

                resultado.append(
                    Proveedor(
                        Nombre=proveedor.Nombre,
                        Apellido=proveedor.Apellido,
                        Cedula=proveedor.Cedula,
                        NumeroContacto=proveedor.NumeroContacto,
                        CorreoContacto=proveedor.CorreoContacto,
                        Empresa=proveedor.Empresa
                    )
                )
            except Exception as e:
                print("Error al cosultar proveedor por cedula "+ str(e))

        return resultado

    def crear(self, proveedor:Proveedor) -> bool:
        resultado:bool = False
        try:
            proveedorNuevo = ProveedorDB(
                Nombre= proveedor.Nombre,
                Apellido = proveedor.Apellido,
                Cedula = proveedor.Cedula,
                NumeroContacto = proveedor.NumeroContacto,
                CorreoContacto= proveedor.CorreoContacto,
                Empresa = proveedor.Empresa
            )
            self.Session.add(proveedorNuevo)
            self.Session.commit()
            resultado = True
        except Exception as e:
            print("Error al crear proveedor " + str(e))

        return resultado

    def actualizar(self, proveedor:Proveedor) -> bool:
        resultado: ProveedorDB| None = None

        try:
            resultado = self.Session.exec(select(ProveedorDB).where
                                                (ProveedorDB.Cedula == proveedor.Cedula)).first()
        except Exception as e:
            print("error al consultar proveedor "+ str(e))
            return False

        for clave, valor in proveedor.model_dump().items():
            setattr(resultado, clave, valor)

        try:
            self.Session.commit()
            self.Session.refresh(resultado)
            return True
        except Exception as e:
            print("Error al actualizar registro "+ str(e))

        return False

    def eliminar(self, cedula:str):
        resultado: ProveedorDB | None = None

        try:
            resultado = self.Session.exec(select(ProveedorDB).where(ProveedorDB.Cedula == cedula)).first()
        except Exception as e:
            print("Error al consultar proveedor " + str(e))
            return False

        try:
            self.Session.delete(resultado)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al eliminar proveedor " + str(e))

        return False




