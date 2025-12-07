# src/config/settings.py
"""
⚙️ CONFIGURACIÓN DEL SISTEMA - SOW AUTOMATION

Variables de entorno y constantes globales
"""

from pathlib import Path
from typing import Final

# ============================================================
# INFORMACIÓN DE LA APLICACIÓN
# ============================================================

APP_NAME: Final[str] = "SOW Automation System"
APP_VERSION: Final[str] = "1.0.0"
APP_DESCRIPTION: Final[str] = "Sistema automático de generación de Statements of Work"

# ============================================================
# RUTAS DEL PROYECTO
# ============================================================

# Ruta base del proyecto
PROJECT_ROOT: Path = Path(__file__).parent.parent.parent

# Directorios principales
SRC_DIR: Path = PROJECT_ROOT / "src"
TEMPLATE_DIR: Path = PROJECT_ROOT / "templates"
OUTPUT_DIR: Path = PROJECT_ROOT / "outputs"
DATA_DIR: Path = PROJECT_ROOT / "data"
LOG_DIR: Path = PROJECT_ROOT / "logs"

# Crear directorios si no existen
for directory in [TEMPLATE_DIR, OUTPUT_DIR, DATA_DIR, LOG_DIR]:
    directory.mkdir(exist_ok=True)

# ============================================================
# CONFIGURACIÓN DE LOGGING
# ============================================================

LOG_LEVEL: Final[str] = "INFO"
LOG_FORMAT: Final[str] = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE: Path = LOG_DIR / "sow_automation.log"

# ============================================================
# CONFIGURACIÓN DE BASE DE DATOS
# ============================================================

DATABASE_URL: str = f"sqlite:///{DATA_DIR / 'sow_automation.db'}"
DATABASE_ECHO: bool = False  # Cambiar a True para debug

# ============================================================
# CONFIGURACIÓN DE STREAMLIT
# ============================================================

STREAMLIT_CONFIG: dict = {
    "page_title": f"{APP_NAME} v{APP_VERSION}",
    "page_icon": "📄",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# ============================================================
# CONFIGURACIÓN DE VALIDACIÓN
# ============================================================

# Límites de datos
MAX_SCOPE_ITEMS: int = 50
MAX_CLIENT_NAME_LENGTH: int = 200
MIN_SERVICE_DESCRIPTION_LENGTH: int = 10
MAX_SERVICE_DESCRIPTION_LENGTH: int = 1000

# ============================================================
# CONFIGURACIÓN DE GENERACIÓN DE DOCUMENTOS
# ============================================================

# Formato de fecha
DATE_FORMAT: Final[str] = "%d/%m/%Y"

# Directorios de templates
TEMPLATE_BASE: Final[str] = "base_sow"
TEMPLATE_EXTENSION: Final[str] = ".docx"

# ============================================================
# CONFIGURACIÓN DE SEGURIDAD
# ============================================================

# Validar emails
VALIDATE_EMAIL: bool = True

# Sanitizar inputs
SANITIZE_INPUTS: bool = True

# ============================================================
# INFORMACIÓN DEBUG
# ============================================================

if __name__ == "__main__":
    print(f"✅ Configuración cargada correctamente")
    print(f"App: {APP_NAME} v{APP_VERSION}")
    print(f"Proyecto: {PROJECT_ROOT}")
    print(f"Templates: {TEMPLATE_DIR}")
    print(f"Outputs: {OUTPUT_DIR}")
    print(f"Logs: {LOG_DIR}")
