# app.py
"""
🚀 STREAMLIT APP - SOW AUTOMATION SYSTEM
Motor de generación automática de Statements of Work
"""

import streamlit as st
from datetime import date, timedelta
from src.models.schemas import (
    SOWRequest,
    ClientData,
    ServiceItem,
    ServiceType
)
from src.config.settings import APP_NAME, APP_VERSION


# ============================================================
# CONFIG STREAMLIT
# ============================================================

st.set_page_config(
    page_title=f"{APP_NAME} v{APP_VERSION}",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# HEADER
# ============================================================

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5em;
        color: #1f6f78;
        margin-bottom: 10px;
    }
    .sub-header {
        font-size: 1.1em;
        color: #666;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<div class="main-header">📋 SOW Automation System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Genera Statements of Work en segundos</div>', unsafe_allow_html=True)

st.divider()

# ============================================================
# SIDEBAR - INFORMACIÓN
# ============================================================

with st.sidebar:
    st.markdown("### 📊 Sistema de Información")
    st.info(f"""
    **Versión:** {APP_VERSION}
    
    **Funcionalidades:**
    - ✅ Formulario validado
    - ✅ Generación Word
    - ✅ Descarga documentos
    """)
    
    st.markdown("---")
    st.markdown("### 🔧 Servicios Disponibles")
    for service in ServiceType:
        st.caption(f"✓ {service.value}")

# ============================================================
# MAIN FORM
# ============================================================

st.markdown("### 🎯 FORMULARIO SOW")
st.info("Completa los campos para generar tu Statement of Work")

# Dividir en 2 columnas
col1, col2 = st.columns(2)

# ---- COLUMNA 1: DATOS CLIENTE ----
with col1:
    st.markdown("#### 👤 Datos del Cliente")
    
    client_name = st.text_input(
        "Nombre de la empresa",
        placeholder="Acme Corporation",
        help="Nombre oficial de la empresa cliente"
    )
    
    client_email = st.text_input(
        "Email de contacto",
        placeholder="john@acme.com",
        help="Email principal del cliente"
    )
    
    client_industry = st.selectbox(
        "Sector industrial",
        options=[
            "Technology",
            "Finance",
            "Healthcare",
            "Retail",
            "Manufacturing",
            "Energy",
            "Other"
        ],
        help="Sector de la empresa cliente"
    )
    
    client_contact = st.text_input(
        "Persona de contacto",
        placeholder="John Doe",
        help="Nombre de la persona de contacto"
    )

# ---- COLUMNA 2: DATOS PROYECTO ----
with col2:
    st.markdown("#### 🎯 Detalles del Proyecto")
    
    service_type = st.selectbox(
        "Tipo de servicio",
        options=[st.value for st in ServiceType],
        help="Selecciona el tipo de servicio a ofrecer"
    )
    
    timeline_weeks = st.slider(
        "Duración del proyecto (semanas)",
        min_value=1,
        max_value=26,
        value=4,
        help="¿Cuántas semanas durará el proyecto?"
    )
    
    start_date = st.date_input(
        "Fecha de inicio",
        value=date.today(),
        help="Cuándo comienza el proyecto"
    )

# ============================================================
# SCOPE ITEMS (SERVICIOS/TAREAS)
# ============================================================

st.divider()
st.markdown("### 📦 ALCANCE DEL PROYECTO")
st.info("Define los servicios/tareas que incluye este SOW")

# Dinámico: Agregar items
num_items = st.number_input(
    "¿Cuántos servicios incluye?",
    min_value=1,
    max_value=10,
    value=2,
    help="Cantidad de items en el alcance"
)

scope_items = []

for i in range(num_items):
    with st.expander(f"📝 Servicio {i+1}", expanded=(i == 0)):
        col_a, col_b = st.columns(2)
        
        with col_a:
            item_name = st.text_input(
                "Nombre del servicio",
                key=f"item_name_{i}",
                placeholder="Penetration Testing",
                help="Nombre breve del servicio"
            )
            
            item_hours = st.number_input(
                "Horas estimadas",
                key=f"item_hours_{i}",
                min_value=1,
                max_value=1000,
                value=40,
                help="Cantidad de horas para este servicio"
            )
        
        with col_b:
            item_rate = st.number_input(
                "Tarifa por hora ($)",
                key=f"item_rate_{i}",
                min_value=10.0,
                max_value=10000.0,
                value=150.0,
                step=10.0,
                help="Tarifa por hora"
            )
        
        item_description = st.text_area(
            "Descripción del servicio",
            key=f"item_description_{i}",
            placeholder="Ingresa una descripción detallada del servicio (mínimo 5 caracteres)",
            height=80,
            help="Descripción completa del servicio - mínimo 5 caracteres"
        )
        
        # Agregar a lista
        if item_name and item_description:
            scope_items.append(
                ServiceItem(
                    name=item_name,
                    description=item_description,
                    hours=int(item_hours),
                    rate=float(item_rate)
                )
            )

# ============================================================
# RESUMEN Y VALIDACIÓN
# ============================================================

st.divider()
st.markdown("### 📊 RESUMEN")

# Calcular totales
if scope_items:
    total_hours = sum(item.hours for item in scope_items)
    total_cost = sum(item.hours * item.rate for item in scope_items)
    
    col_sum1, col_sum2, col_sum3 = st.columns(3)
    
    with col_sum1:
        st.metric(
            label="Total de horas",
            value=f"{total_hours}h",
            delta="estimado"
        )
    
    with col_sum2:
        st.metric(
            label="Costo total",
            value=f"${total_cost:,.0f}",
            delta="estimado"
        )
    
    with col_sum3:
        st.metric(
            label="Duración",
            value=f"{timeline_weeks} semanas",
            delta="proyecto"
        )

# ============================================================
# GENERAR SOW
# ============================================================

st.divider()

if st.button("✨ GENERAR SOW", use_container_width=True, type="primary"):
    # Validar campos
    errors = []
    
    if not client_name:
        errors.append("❌ Nombre de empresa requerido")
    if not client_email:
        errors.append("❌ Email de contacto requerido")
    if not client_contact:
        errors.append("❌ Persona de contacto requerida")
    if not scope_items:
        errors.append("❌ Al menos un servicio es requerido")
    
    if errors:
        st.error("\n".join(errors))
    else:
        try:
            # Crear objeto SOW
            sow_request = SOWRequest(
                service_type=service_type,
                client=ClientData(
                    name=client_name,
                    email=client_email,
                    industry=client_industry,
                    contact_person=client_contact
                ),
                scope_items=scope_items,
                timeline_weeks=timeline_weeks,
                start_date=start_date
            )
            
            st.success("✅ Datos validados correctamente")
            
            with st.expander("👨‍💻 Ver datos en JSON"):
                st.json(sow_request.model_dump())
            
            # ============================================================
            # GENERAR Y DESCARGAR DOCUMENTO
            # ============================================================
            st.divider()
            st.markdown("### 📥 Descargar Documento")
            
            try:
                from src.services.generator import SOWGenerator
                from src.services.template_manager import TemplateManager
                
                # Generar documento
                generator = SOWGenerator()
                doc_bytes = generator.generate(sow_request)
                
                # Preparar nombre archivo
                filename = f"SOW_{sow_request.client.name.replace(' ', '_')}.docx"
                
                # Mostrar botón de descarga
                st.download_button(
                    label="💾 Descargar SOW.docx",
                    data=doc_bytes,
                    file_name=filename,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
                
                st.success("✅ Documento generado correctamente")
                st.info(f"💡 Archivo listo: {filename}")
                
            except Exception as e:
                st.error(f"❌ Error generando documento: {str(e)}")
                st.info("Verifica que python-docx esté instalado: pip install python-docx")
        
        except Exception as e:
            st.error(f"❌ Error de validación: {str(e)}")
            st.info("Por favor, revisa los datos ingresados")

# ============================================================
# FOOTER
# ============================================================

st.divider()
st.markdown("""
    <div style='text-align: center; color: #999; font-size: 0.9em;'>
    <p>SOW Automation System v{} | Powered by Streamlit</p>
    </div>
    """.format(APP_VERSION), unsafe_allow_html=True)
