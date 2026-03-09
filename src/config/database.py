# Database configuration
DATABASE_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "timeout": 10,  # Reduzido de 30s para 10s
    "pool_size": 20,
    "max_overflow": 10,
    "pool_recycle": 3600,
}
