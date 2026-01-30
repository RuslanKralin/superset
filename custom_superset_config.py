from superset.config import *

# Явно включаем поддержку MS SQL
FEATURE_FLAGS = {
    "ENABLE_TEMPLATE_PROCESSING": True,
}

# Разрешаем все database engines
PREVENT_UNSAFE_DB_CONNECTIONS = False
