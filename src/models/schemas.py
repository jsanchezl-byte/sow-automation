# src/models/schemas.py
"""
📋 MODELOS DE DATOS - SOW AUTOMATION SYSTEM

Define las estructuras de datos validadas con Pydantic v2
Type hints completos para máxima seguridad
"""

from pydantic import BaseModel, EmailStr, Field, field_validator
from enum import Enum
from datetime import date
from typing import List, Optional
import json


# ============================================================
# ENUMS - TIPOS DE SERVICIOS
# ============================================================

class ServiceType(str, Enum):
    """Tipos de servicios que se pueden ofrecer"""
    
    penetration_testing = "Penetration Testing"
    vulnerability_assessment = "Vulnerability Assessment"
    code_review = "Code Review"
    security_audit = "Security Audit"
    consulting = "Consulting"
    training = "Training"
    incident_response = "Incident Response"
    compliance = "Compliance"
    other = "Other"
    
    def __str__(self) -> str:
        return self.value


# ============================================================
# MODELOS PYDANTIC V2
# ============================================================

class ServiceItem(BaseModel):
    """
    Representa un servicio o tarea dentro del SOW
    
    Ejemplo:
        item = ServiceItem(
            name="Penetration Testing",
            description="Full scope external testing",
            hours=40,
            rate=150.0
        )
    """
    
    name: str = Field(
        ..., 
        min_length=3, 
        max_length=100,
        description="Nombre del servicio"
    )
    
    description: str = Field(
        ...,
        min_length=5,
        max_length=1000,
        description="Descripción detallada del servicio"
    )
    
    hours: int = Field(
        ...,
        ge=1,
        le=1000,
        description="Horas estimadas para este servicio"
    )
    
    rate: float = Field(
        ...,
        gt=0,
        le=10000,
        description="Tarifa por hora en USD"
    )
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Penetration Testing",
                "description": "Full scope external network penetration testing",
                "hours": 40,
                "rate": 150.0
            }
        }
    }


class ClientData(BaseModel):
    """
    Información del cliente
    
    Ejemplo:
        client = ClientData(
            name="Acme Corp",
            email="john@acme.com",
            industry="Finance",
            contact_person="John Doe"
        )
    """
    
    name: str = Field(
        ...,
        min_length=2,
        max_length=200,
        description="Nombre oficial de la empresa"
    )
    
    email: EmailStr = Field(
        ...,
        description="Email de contacto válido"
    )
    
    industry: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Sector industrial del cliente"
    )
    
    contact_person: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Nombre de la persona de contacto"
    )
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Acme Corporation",
                "email": "john@acme.com",
                "industry": "Finance",
                "contact_person": "John Doe"
            }
        }
    }


class SOWRequest(BaseModel):
    """
    Request completo para generar un Statement of Work
    
    Validación:
    - Todos los campos son requeridos
    - Emails deben ser válidos
    - Strings tienen longitud mínima/máxima
    - Números tienen rangos válidos
    
    Ejemplo:
        sow = SOWRequest(
            service_type="penetration_testing",
            client=ClientData(...),
            scope_items=[ServiceItem(...)],
            timeline_weeks=4,
            start_date=date.today()
        )
    """
    
    service_type: str = Field(
        ...,
        description="Tipo de servicio principal"
    )
    
    client: ClientData = Field(
        ...,
        description="Datos del cliente"
    )
    
    scope_items: List[ServiceItem] = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Lista de servicios/tareas en el alcance"
    )
    
    timeline_weeks: int = Field(
        default=4,
        ge=1,
        le=52,
        description="Duración del proyecto en semanas"
    )
    
    start_date: date = Field(
        ...,
        description="Fecha de inicio del proyecto"
    )
    
    @field_validator('scope_items')
    @classmethod
    def validate_scope_items(cls, v: List[ServiceItem]) -> List[ServiceItem]:
        """Validar que al menos un item existe"""
        if not v:
            raise ValueError("Al menos un servicio es requerido")
        return v
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "service_type": "Penetration Testing",
                "client": {
                    "name": "Acme Corporation",
                    "email": "john@acme.com",
                    "industry": "Finance",
                    "contact_person": "John Doe"
                },
                "scope_items": [
                    {
                        "name": "External Penetration Test",
                        "description": "Full scope external network penetration testing",
                        "hours": 40,
                        "rate": 150.0
                    }
                ],
                "timeline_weeks": 4,
                "start_date": "2025-01-15"
            }
        }
    }


# ============================================================
# TIPOS DE RESPUESTA
# ============================================================

class SOWResponse(BaseModel):
    """Respuesta después de generar un SOW"""
    
    success: bool
    message: str
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "success": True,
                "message": "SOW generado exitosamente",
                "file_path": "/outputs/SOW_Acme.docx",
                "file_size": 45000
            }
        }
    }


# ============================================================
# VALIDACIÓN DE EJEMPLO - SIN ERRORES
# ============================================================

if __name__ == "__main__":
    """Prueba rápida de validación con Pydantic v2"""
    
    from datetime import date
    
    try:
        # Crear SOW de prueba
        sow = SOWRequest(
            service_type="penetration_testing",
            client=ClientData(
                name="Test Company",
                email="test@company.com",
                industry="Tech",
                contact_person="John Doe"
            ),
            scope_items=[
                ServiceItem(
                    name="Penetration Testing",
                    description="Full scope external penetration testing",
                    hours=40,
                    rate=150.0
                )
            ],
            timeline_weeks=4,
            start_date=date.today()
        )
        
        # Mostrar resultado
        print("✅ Validación exitosa")
        
        # Convertir a dict y mostrar con JSON (v2 style)
        sow_dict = sow.model_dump()
        sow_json = json.dumps(sow_dict, indent=2, default=str)
        print(sow_json)
        
    except Exception as e:
        print(f"❌ Error de validación: {str(e)}")
