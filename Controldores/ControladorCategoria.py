from DDBB.Manager import DB
from DDBB.Tablas import CategoriaProducto
from sqlmodel import Session, select

class ControladorCategoria():
    def __init__(self):
        self.Manager = DB()
        self.Session = self.Manager.get_session()

    def crear(self, categoria: str) -> bool:
        try:
            categoriaNueva = CategoriaProducto(Nombre = categoria)
            self.Session.add(categoriaNueva)
            self.Session.commit()
            return True
        except Exception as e:
            print("Error al crear Categoria " + str(e))
        return False

    def obtener(self) -> list[str]:
        resultado = []
        try:
            categorias = self.Session.exec(select(CategoriaProducto)).all()
            for categoria in categorias:
                resultado.append(categoria.Nombre)
        except Exception as e:
            print("Error al cosultar categorias " + str(e))

        return resultado