from DDBB.Manager import DB
from DDBB.Tablas import Usuario as UsuarioDB, Trabajador as TrabajadorDB
from Modelos.Modelos import Usuario
from sqlmodel import Session, select


class ControladorUsuario():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()

    def crear(self, usuario: Usuario, codigoAdmin: str) -> bool:
        admin: UsuarioDB |None = None
        trabajador: TrabajadorDB | None = None
        try:
            admin = self.Session.exec(select(UsuarioDB).where(UsuarioDB.Contraseña == codigoAdmin)).first()
        except Exception as e:
            print("Error al consultar usuario administrador " + str(e))
            return False
        try:
            trabajador = self.Session.exec(select(TrabajadorDB).where(TrabajadorDB.Cedula == usuario.Trabajador)).first()
        except Exception as e:
            print("Error al consultar trabajador " + str(e))
            return False

        if trabajador is None:
            print("No existe trabajador con dicha identificacion " )
            return False

        if admin is None:
            print("No existe administrador con dicho codigo")
            return False

        try:
            usuarioNuevo= UsuarioDB(
                Username = usuario.Username,
                Contraseña = usuario.Contraseña,
                Rol = usuario.Rol,
                Trabajador = usuario.Trabajador
            )
            self.Session.add(usuarioNuevo)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al registar nuevo usuario al sistema " + str(e))

        return False

    def obterner(self, username:str) -> Usuario | None:
        resultado:Usuario |None = None

        try:
            usuario = self.Session.exec(select(UsuarioDB).where(UsuarioDB.Username == username)).first()
            resultado = Usuario(
                Username = usuario.Username,
                Contraseña= usuario.Contraseña,
                Rol= usuario.Rol,
                Trabajador= usuario.Trabajador
            )
        except Exception as e:
            print("Error al consultar usuario " + str(e))

        return resultado