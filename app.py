# app.py
"""
SOW Automation - Aplicación Streamlit
Interfaz para generar Statements of Work automáticamente
"""

import streamlit as st
from datetime import date, datetime
from src.models.schemas import SOWRequest, ClientData, ServiceItem

# ============================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================

st.set_page_config(
    page_title="SOW Generator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# HEADER
# ============================================

st.title("🔒 Generador Automático de SOW")
st.markdown("**Crea Statements of Work profesionales en segundos**")
st.divider()

# ============================================
# CREAR TABS
# ============================================

tab1, tab2, tab3 = st.tabs([
    "📝 Generar SOW",
    "📊 Información",
    "⚙️ Configuración"
])

# ============================================
# TAB 1: GENERAR SOW
# ============================================

with tab1:
    st.header("Crear Nuevo SOW")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Datos del Cliente")
        
        client_name = st.text_input(
            "Nombre de Empresa",
            value="Acme Corporation",
            help="Nombre completo de la empresa cliente"
        )
        
        client_email = st.text_input(
            "Email de Contacto",
            value="john@acme.com",
            help="Email válido del cliente"
        )
        
        industry = st.selectbox(
            "Industria/Sector",
            [
                "Finance",
                "Healthcare",
                "Technology",
                "Retail",
                "Manufacturing",
                "Government",
                "Education",
                "Otro"
            ],
            help="Sector económico del cliente"
        )
        
        contact_person = st.text_input(
            "Persona de Contacto",
            value="John Doe",
            help="Nombre del responsable del proyecto"
        )
    
    with col2:
        st.subheader("⚙️ Datos del Servicio")
        
        service_type = st.selectbox(
            "Tipo de Servicio",
            [
                "penetration_testing",
                "security_audit",
                "incident_response",
                "compliance_consulting",
                "vulnerability_assessment"
            ],
            help="Selecciona el tipo de servicio de ciberseguridad"
        )
        
        timeline_weeks = st.slider(
            "Duración del Proyecto",
            min_value=1,
            max_value=24,
            value=4,
            step=1,
            help="Duración estimada en semanas"
        )
        
        start_date = st.date_input(
            "Fecha de Inicio",
            value=date.today(),
            help="Cuándo comienza el proyecto"
        )
    
    st.divider()
    
    st.subheader("💼 Scope de Trabajo (Items de Servicio)")
    
    num_items = st.number_input(
        "¿Cuántos items de servicio?",
        min_value=1,
        max_value=10,
        value=2,
        help="Número de servicios incluidos en el SOW"
    )
    
    scope_items = []
    
    for i in range(num_items):
        st.markdown(f"**Item {i+1}**")
        
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            service_name = st.text_input(
                f"Nombre del Servicio {i+1}",
                value=f"Service {i+1}" if i > 0 else "External Penetration Test",
                key=f"service_name_{i}",
                help="Descripción breve del servicio"
            )
        
        with col2:
            hours = st.number_input(
                f"Horas {i+1}",
                min_value=1,
                max_value=1000,
                value=40,
                key=f"hours_{i}",
                help="Horas de trabajo estimadas"
            )
        
        with col3:
            rate = st.number_input(
                f"Tarifa USD/h {i+1}",
                min_value=50.0,
                max_value=500.0,
                value=150.0,
                step=10.0,
                key=f"rate_{i}",
                help="Tarifa por hora en dólares"
            )
        
        if service_name:
            scope_items.append(ServiceItem(
                name=service_name,
                description=service_name,
                hours=int(hours),
                rate=float(rate)
            ))
        
        st.divider()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("✨ GENERAR SOW", use_container_width=True):
            
            try:
                if not scope_items:
                    st.error("❌ Debes ingresar al menos un item de servicio")
                else:
                    sow_request = SOWRequest(
                        service_type=service_type,
                        client=ClientData(
                            name=client_name,
                            email=client_email,
                            industry=industry,
                            contact_person=contact_person
                        ),
                        scope_items=scope_items,
                        timeline_weeks=timeline_weeks,
                        start_date=start_date
                    )
                    
                    st.success(f"✅ SOW validado correctamente para {client_name}")
                    
                    st.markdown("### 📊 Resumen del SOW")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Cliente", client_name)
                    with col2:
                        st.metric("Tipo", service_type)
                    with col3:
                        st.metric("Duración", f"{timeline_weeks} sem")
                    with col4:
                        total_hours = sum(item.hours for item in scope_items)
                        st.metric("Total Horas", total_hours)
                    
                    st.markdown("### 📋 Items Incluidos")
                    for i, item in enumerate(scope_items, 1):
                        with st.expander(f"Item {i}: {item.name}"):
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.write(f"**Horas:** {item.hours}")
                            with col2:
                                st.write(f"**Tarifa:** ${item.rate}/h")
                            with col3:
                                st.write(f"**Subtotal:** ${item.hours * item.rate:,.2f}")
                    
                    with st.expander("👨‍💻 Ver datos en JSON"):
                        st.json(sow_request.dict())
                    
                    st.info("✅ Datos validados. Próximo paso: Generar documento Word (en desarrollo)")
                    
            except Exception as e:
                st.error(f"❌ Error en validación: {str(e)}")
                st.info("Por favor, revisa los datos e intenta de nuevo")

# ============================================
# TAB 2: INFORMACIÓN
# ============================================

with tab2:
    st.header("ℹ️ Información del Proyecto")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔄 Estado Actual")
        st.markdown("""
        - ✅ Validación de datos
        - ✅ Modelo de datos Pydantic
        - 🔄 Generación de documentos (en desarrollo)
        - ❌ Descarga de documentos (próximo)
        - ❌ Historial en BD (próximo)
        """)
    
    with col2:
        st.markdown("### 📅 Roadmap")
        st.markdown("""
        **Semana 1:** Planificación ✅
        **Semana 2:** Generador Core 🔄
        **Semana 3:** MVP Streamlit 🔄
        **Semana 4:** Integración BD
        **Semana 5:** Producción
        """)

# ============================================
# TAB 3: CONFIGURACIÓN
# ============================================

with tab3:
    st.header("⚙️ Configuración del Sistema")
    
    st.markdown("### 📊 Estado del Sistema")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Versión", "1.0")
    
    with col2:
        st.metric("Estado", "✅ Desarrollo")
    
    with col3:
        st.metric("Año", "2024")

# ============================================
# FOOTER
# ============================================

st.divider()
st.markdown("""
---
**SOW Automation v1.0** | Generador de Statements of Work  
Desarrollado con ❤️ | 2024
""")
