from sqlmodel import Session, SQLModel, create_engine, select
from DDBB.Tablas import Usuario

class DB():
    def __init__(self, sqliteFileName: str = "app.db"):
        self.sqliteUrl = f"sqlite:///{sqliteFileName}"
        self.connect_args = {"check_same_thread": False}
        self.engine = create_engine(self.sqliteUrl, connect_args=self.connect_args)

    def create_db_and_tables(self):
        SQLModel.metadata.create_all(self.engine)
        session = self.get_session()
        resultado: Usuario | None = session.exec(select(Usuario).where(Usuario.Username == "admin")).first()

        if resultado is None:
            usuarioAdmin = Usuario(
                Username="admin",
                Contraseña="Admin",
                Rol="Administrador"
            )
            session.add(usuarioAdmin)
            session.commit()
    def get_session(self):
        with Session(self.engine) as session:
            return session