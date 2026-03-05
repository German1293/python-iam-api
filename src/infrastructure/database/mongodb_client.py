# src/infrastructure/database/mongodb_client.py

from pymongo import MongoClient
from pymongo.database import Database
import os
from threading import Lock

class MongoDBClient:
    """
    Cliente de MongoDB reutilizable con pool de conexiones interno (PyMongo).
    Esta clase asegura que solo exista un cliente compartido por proceso.
    """

    _instance = None
    _lock = Lock()

    def __new__(cls, *args, **kwargs):
        # Singleton thread-safe
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(MongoDBClient, cls).__new__(cls)
        return cls._instance

    def __init__(
        self,
        uri: str = None,
        db_name: str = None,
        **client_options
    ):
        """
        Inicializa la instancia. Sólo se ejecuta realmente una vez.
        :param uri: URI de conexión (opcional, si ya viene desde entorno)
        :param db_name: nombre de la base de datos
        :param client_options: parámetros para MongoClient (maxPoolSize, etc.)
        """
        if hasattr(self, "_initialized") and self._initialized:
            return

        self.uri = uri or os.getenv("MONGODB_URI")
        if not self.uri:
            raise ValueError("MONGODB_URI no está definido")

        self.db_name = db_name or os.getenv("MONGODB_DB_NAME")
        if not self.db_name:
            raise ValueError("MONGODB_DB_NAME no está definido")

        # Crea el cliente una sola vez; PyMongo maneja pool internamente
        self._client = MongoClient(self.uri, **client_options)
        self._db: Database = self._client[self.db_name]

        self._initialized = True

    @property
    def client(self) -> MongoClient:
        """
        Retorna la instancia de MongoClient.
        """
        return self._client

    @property
    def db(self) -> Database:
        """
        Retorna la instancia de Database (para obtener colecciones).
        """
        return self._db

    def close(self) -> None:
        """
        Cierra el cliente de MongoDB (opcional). Normalmente no se llama
        hasta apagado de la app.
        """
        if self._client:
            self._client.close()
            self._initialized = False

    def __enter__(self):
        """
        Permite contexto (with MongoDBClient(...) as client).
        """
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Cierra la conexión al terminar el contexto opcional.
        """
        self.close()