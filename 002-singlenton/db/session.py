from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


class SessionManager:
    _instance = None
    _session = None  # Class-level variable to hold the single instance

    def __new__(cls, *args, **kwargs):
        """
        __new__ is called before __init__. It controls instance creation.
        """
        if cls._instance is None:
            # If no instance exists, create one and store it.
            cls._instance = super(SessionManager, cls).__new__(cls)
        return cls._instance

    def __init__(self, database_url="sqlite:///store.db"):
        # The constructor will only run the first time a new instance is created.
        if not hasattr(self, "_initialized"):  # Prevents re-initialization
            self.engine = create_engine(database_url)
            self.Session = sessionmaker(bind=self.engine)
            self._session = self.Session()
            self.Base = declarative_base()
            self._initialized = True

    def get_session(self):
        """
        Returns a new session instance from the session maker.
        """
        return self._session

    def get_base(self):
        return self.Base

    def create_tables(self):
        self.Base.metadata.create_all(self.engine)
