# src/config/settings.py
"""
Configuración global del proyecto SOW Automation
Esta es la primera vez que ejecutamos código Python del proyecto
"""

from pathlib import Path

# ============================================
# RUTAS - Funcionan perfectamente en Mac
# ============================================

PROJECT_ROOT = Path(__file__).parent.parent.parent
TEMPLATE_DIR = PROJECT_ROOT / "templates"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
DATABASE_DIR = PROJECT_ROOT / "database"

# ============================================
# CONFIGURACIÓN
# ============================================

DEBUG = True
LOG_LEVEL = "INFO"
DATABASE_URL = f"sqlite:///{DATABASE_DIR}/sow.db"

# ============================================
# VERIFICACIÓN - Para debuggear
# ============================================

if __name__ == "__main__":
    print("=" * 60)
    print("✓ VERIFICACIÓN DE CONFIGURACIÓN")
    print("=" * 60)
    print(f"✓ Project root:        {PROJECT_ROOT}")
    print(f"✓ Template directory:  {TEMPLATE_DIR}")
    print(f"✓ Output directory:    {OUTPUT_DIR}")
    print(f"✓ Database directory:  {DATABASE_DIR}")
    print(f"✓ Database URL:        {DATABASE_URL}")
    print("=" * 60)
    print("✓ SETUP CORRECTO - Continuar con siguiente paso")
    print("=" * 60)
