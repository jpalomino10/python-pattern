from db.session import SessionManager


class UnitOfWork:
    def __init__(self, **repositories):
        self._repositories = repositories
        self.session = SessionManager().get_session()

    def __getattr__(self, name):
        """Permite acceder como atributo: uow.shipment_repo"""
        if name in self._repositories:
            return self._repositories[name]
        raise AttributeError(f"Repositorio '{name}' no encontrado")

    def __enter__(self):
        print("[UnitOfWork] Iniciando transacción...")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
        self.session.close()

    def commit(self):
        print("[UnitOfWork] Confirmando cambios...")
        self.session.commit()

    def rollback(self):
        print("[UnitOfWork] Revirtiendo cambios...")
        self.session.rollback()
