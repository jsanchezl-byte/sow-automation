"""
src/services/generator.py - Generador SOW con sistema modular
"""

from src.models.schemas import SOWRequest
from src.services.template_manager import TemplateManager
from src.config.settings import OUTPUT_DIR
from datetime import datetime
from io import BytesIO
import logging

logger = logging.getLogger(__name__)


class SOWGenerator:
    """🚀 Generador de SOW con templates modulares"""
    
    def __init__(self):
        self.template_manager = TemplateManager()
    
    def generate(self, sow_request: SOWRequest) -> bytes:
        """
        Genera SOW usando:
        1. Template maestro (base_sow.docx)
        2. Templates específicos por servicio
        3. Inyección de datos dinámicos
        """
        
        try:
            # 1. Cargar o crear template maestro
            doc = self.template_manager.load_or_create_base()
            logger.info("✅ Template maestro cargado")
            
            # 2. Preparar reemplazos globales
            replacements = self._prepare_replacements(sow_request)
            
            # 3. Reemplazar placeholders globales
            doc = self.template_manager.replace_placeholders(doc, replacements)
            logger.info("✅ Placeholders reemplazados")
            
            # 4. Inyectar servicios modulares
            doc = self._inject_services(doc, sow_request)
            logger.info("✅ Servicios inyectados")
            
            # 5. Guardar en memoria
            return self._save_to_bytes(doc)
        
        except Exception as e:
            logger.error(f"❌ Error generando SOW: {str(e)}")
            raise
    
    def _prepare_replacements(self, sow_request: SOWRequest) -> dict:
        """Prepara diccionario de reemplazos"""
        
        total_hours = sum(item.hours for item in sow_request.scope_items)
        total_cost = sum(item.hours * item.rate for item in sow_request.scope_items)
        
        return {
            "{{CLIENT_NAME}}": sow_request.client.name,
            "{{CLIENT_EMAIL}}": sow_request.client.email,
            "{{CLIENT_INDUSTRY}}": sow_request.client.industry,
            "{{CLIENT_CONTACT}}": sow_request.client.contact_person,
            "{{SERVICE_TYPE}}": sow_request.service_type,
            "{{START_DATE}}": sow_request.start_date.strftime("%d/%m/%Y"),
            "{{TIMELINE_WEEKS}}": str(sow_request.timeline_weeks),
            "{{TOTAL_HOURS}}": str(total_hours),
            "{{TOTAL_COST}}": f"{total_cost:,.2f}",
            "{{FOOTER_TEXT}}": f"Generado por SOW Automation System | {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        }
    
    def _inject_services(self, doc, sow_request: SOWRequest):
        """Inyecta cada servicio con su template específico"""
        
        for idx, item in enumerate(sow_request.scope_items, 1):
            logger.info(f"Procesando servicio {idx}: {item.name}")
            
            # Obtener template del servicio (o None si no existe)
            service_template = self.template_manager.get_service_template(item.name)
            
            # Inyectar en documento maestro
            doc = self.template_manager.inject_service_section(doc, service_template, item)
        
        return doc
    
    def _save_to_bytes(self, doc) -> bytes:
        """Guarda documento en bytes para descargar"""
        
        doc_stream = BytesIO()
        doc.save(doc_stream)
        doc_stream.seek(0)
        return doc_stream.getvalue()
