# src/models/schemas.py
"""
Modelos de datos con Pydantic
Define la estructura y validación de datos para el proyecto
"""

from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import date


class ClientData(BaseModel):
    """
    Datos del cliente - Valida automáticamente
    
    Ejemplo:
        ClientData(
            name="Acme Corp",
            email="john@acme.com",
            industry="Finance",
            contact_person="John Doe"
        )
    """
    name: str = Field(
        ..., 
        min_length=1, 
        max_length=150,
        description="Nombre de la empresa"
    )
    email: EmailStr  # Valida que sea email válido automáticamente
    industry: str = Field(
        ...,
        description="Industria/sector del cliente"
    )
    contact_person: str = Field(
        ...,
        description="Persona de contacto principal"
    )
    phone: Optional[str] = Field(
        None,
        description="Teléfono del cliente (opcional)"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Acme Corporation",
                "email": "john@acme.com",
                "industry": "Finance",
                "contact_person": "John Doe",
                "phone": "+1-555-0123"
            }
        }


class ServiceItem(BaseModel):
    """
    Item individual de servicio en el SOW
    
    Ejemplo:
        ServiceItem(
            name="External Penetration Test",
            description="Full scope external penetration testing",
            hours=40,
            rate=150.0
        )
    """
    name: str = Field(
        ...,
        description="Nombre del servicio"
    )
    description: str = Field(
        ...,
        description="Descripción detallada del servicio"
    )
    hours: int = Field(
        ..., 
        ge=1, 
        le=1000,
        description="Número de horas (1-1000)"
    )
    rate: float = Field(
        ..., 
        ge=50, 
        le=500,
        description="Tarifa por hora en USD (50-500)"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "name": "External PT",
                "description": "Full scope testing",
                "hours": 40,
                "rate": 150.0
            }
        }


class SOWRequest(BaseModel):
    """
    Solicitud principal para generar un SOW
    Contiene todo lo necesario para crear un documento
    
    Ejemplo:
        SOWRequest(
            service_type="penetration_testing",
            client=ClientData(...),
            scope_items=[ServiceItem(...)],
            timeline_weeks=4,
            start_date=date(2024, 1, 15)
        )
    """
    service_type: str = Field(
        ...,
        description="Tipo de servicio (penetration_testing, security_audit, etc)"
    )
    client: ClientData = Field(
        ...,
        description="Datos del cliente"
    )
    scope_items: List[ServiceItem] = Field(
        ...,
        min_items=1,
        description="Al menos 1 item de servicio requerido"
    )
    timeline_weeks: int = Field(
        ..., 
        ge=1, 
        le=24,
        description="Duración del proyecto en semanas (1-24)"
    )
    start_date: date = Field(
        ...,
        description="Fecha de inicio del proyecto"
    )
    
    class Config:
        schema_extra = {
            "example": {
                "service_type": "penetration_testing",
                "client": {
                    "name": "Acme Corporation",
                    "email": "john@acme.com",
                    "industry": "Finance",
                    "contact_person": "John Doe"
                },
                "scope_items": [
                    {
                        "name": "External PT",
                        "description": "Full scope external test",
                        "hours": 40,
                        "rate": 150.0
                    }
                ],
                "timeline_weeks": 4,
                "start_date": "2024-01-15"
            }
        }


# ============================================
# PRUEBA RÁPIDA
# ============================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("✓ PRUEBA DE MODELOS PYDANTIC")
    print("="*60 + "\n")
    
    try:
        print("Test 1: Crear cliente válido...")
        client = ClientData(
            name="Acme Corporation",
            email="john@acme.com",
            industry="Finance",
            contact_person="John Doe"
        )
        print(f"  ✅ Cliente creado: {client.name}")
        print(f"     Email: {client.email}\n")
    except Exception as e:
        print(f"  ❌ Error: {e}\n")
    
    try:
        print("Test 2: Crear servicio válido...")
        service = ServiceItem(
            name="External Penetration Test",
            description="Full scope external test",
            hours=40,
            rate=150.0
        )
        print(f"  ✅ Servicio creado: {service.name}")
        print(f"     Horas: {service.hours}\n")
    except Exception as e:
        print(f"  ❌ Error: {e}\n")
    
    try:
        print("Test 3: Crear SOW completo...")
        sow = SOWRequest(
            service_type="penetration_testing",
            client=ClientData(
                name="Acme Corporation",
                email="john@acme.com",
                industry="Finance",
                contact_person="John Doe"
            ),
            scope_items=[
                ServiceItem(
                    name="External PT",
                    description="Full scope external",
                    hours=40,
                    rate=150.0
                )
            ],
            timeline_weeks=4,
            start_date=date(2024, 1, 15)
        )
        print(f"  ✅ SOW creado para: {sow.client.name}\n")
    except Exception as e:
        print(f"  ❌ Error: {e}\n")
    
    print("="*60)
    print("✓ TESTS COMPLETADOS")
    print("="*60 + "\n")
