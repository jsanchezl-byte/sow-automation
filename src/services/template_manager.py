"""
src/services/template_manager.py - Gestor de templates modular
"""

from pathlib import Path
from typing import Optional
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from src.config.settings import TEMPLATE_DIR
from src.models.schemas import SOWRequest, ServiceItem
from io import BytesIO
import logging


logger = logging.getLogger(__name__)


class TemplateManager:
    """🎯 Gestor de templates maestro + servicios modulares"""
    
    def __init__(self):
        self.base_template = TEMPLATE_DIR / "base_sow.docx"
        self.service_templates_dir = TEMPLATE_DIR / "services"
        self.sections_dir = TEMPLATE_DIR / "sections"
    
    def load_or_create_base(self) -> Document:
        """Carga template maestro o crea uno nuevo si no existe"""
        
        if self.base_template.exists():
            logger.info(f"✅ Cargando template maestro: {self.base_template}")
            return Document(str(self.base_template))
        else:
            logger.warning(f"⚠️ Template maestro no existe. Creando nuevo...")
            return self._create_base_template()
    
    def _create_base_template(self) -> Document:
        """Crea template maestro con estructura base"""
        
        doc = Document()
        
        # Título principal
        title = doc.add_heading('STATEMENT OF WORK (SOW)', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Fecha
        date_para = doc.add_paragraph()
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        date_run = date_para.add_run('Documento Confidencial')
        date_run.font.size = Pt(10)
        date_run.font.italic = True
        
        doc.add_paragraph('_' * 80)
        
        # ============================================================
        # SECCIÓN: INFORMACIÓN DEL CLIENTE
        # ============================================================
        doc.add_heading('📋 INFORMACIÓN DEL CLIENTE', level=1)
        
        client_table = doc.add_table(rows=4, cols=2)
        client_table.style = 'Light Grid Accent 1'
        
        client_data = [
            ("Empresa", "{{CLIENT_NAME}}"),
            ("Email", "{{CLIENT_EMAIL}}"),
            ("Sector", "{{CLIENT_INDUSTRY}}"),
            ("Contacto", "{{CLIENT_CONTACT}}")
        ]
        
        for idx, (label, value) in enumerate(client_data):
            cells = client_table.rows[idx].cells
            cells[0].text = label
            cells[1].text = value
        
        # ============================================================
        # SECCIÓN: DETALLES DEL PROYECTO
        # ============================================================
        doc.add_heading('🎯 DETALLES DEL PROYECTO', level=1)
        
        project_table = doc.add_table(rows=3, cols=2)
        project_table.style = 'Light Grid Accent 1'
        
        project_data = [
            ("Tipo de Servicio", "{{SERVICE_TYPE}}"),
            ("Fecha de Inicio", "{{START_DATE}}"),
            ("Duración", "{{TIMELINE_WEEKS}} semanas")
        ]
        
        for idx, (label, value) in enumerate(project_data):
            cells = project_table.rows[idx].cells
            cells[0].text = label
            cells[1].text = value
        
        # ============================================================
        # SECCIÓN: ALCANCE DEL PROYECTO (Placeholder para servicios)
        # ============================================================
        doc.add_heading('📦 ALCANCE DEL PROYECTO', level=1)
        
        # Marcador para inyectar servicios
        scope_para = doc.add_paragraph()
        scope_para.text = "{{SERVICES_CONTENT}}"
        scope_para.style = 'Normal'
        
        # ============================================================
        # SECCIÓN: RESUMEN ECONÓMICO
        # ============================================================
        doc.add_heading('💰 RESUMEN ECONÓMICO', level=2)
        
        summary_table = doc.add_table(rows=3, cols=2)
        summary_table.style = 'Light Grid Accent 1'
        
        summary_data = [
            ("Total de Horas", "{{TOTAL_HOURS}}h"),
            ("Costo Total", "${{TOTAL_COST}}"),
            ("Duración del Proyecto", "{{TIMELINE_WEEKS}} semanas")
        ]
        
        for idx, (label, value) in enumerate(summary_data):
            cells = summary_table.rows[idx].cells
            cells[0].text = label
            cells[1].text = value
        
        # ============================================================
        # SECCIÓN: TÉRMINOS Y CONDICIONES
        # ============================================================
        doc.add_heading('⚖️ TÉRMINOS Y CONDICIONES', level=1)
        
        terms = [
            "Este SOW es válido por 30 días desde la fecha de emisión.",
            "El pago es requerido al inicio del proyecto.",
            "Cambios adicionales serán cotizados por separado.",
            "La confidencialidad será mantenida en todo momento.",
            "Reportes serán entregados según lo acordado."
        ]
        
        for term in terms:
            doc.add_paragraph(term, style='List Bullet')
        
        # ============================================================
        # FOOTER
        # ============================================================
        doc.add_paragraph()
        doc.add_paragraph('_' * 80)
        
        footer_para = doc.add_paragraph()
        footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer_run = footer_para.add_run("{{FOOTER_TEXT}}")
        footer_run.font.size = Pt(9)
        footer_run.font.color.rgb = RGBColor(128, 128, 128)
        
        return doc
    
    def replace_placeholders(self, doc: Document, replacements: dict) -> Document:
        """
        Reemplaza placeholders {{KEY}} en el documento
        
        Reemplaza en:
        - Párrafos
        - Tablas
        - Headers/Footers
        """
        
        # Reemplazar en párrafos
        for paragraph in doc.paragraphs:
            for key, value in replacements.items():
                if key in paragraph.text:
                    self._replace_in_paragraph(paragraph, key, str(value))
        
        # Reemplazar en tablas
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        for key, value in replacements.items():
                            if key in para.text:
                                self._replace_in_paragraph(para, key, str(value))
        
        return doc
    
    def _replace_in_paragraph(self, paragraph, key: str, value: str):
        """Reemplaza clave en párrafo preservando formato"""
        
        if key in paragraph.text:
            # Buscar el run que contiene la clave
            for run in paragraph.runs:
                if key in run.text:
                    run.text = run.text.replace(key, value)
                    return
            
            # Si no encontró en runs, reemplazar todo
            paragraph.text = paragraph.text.replace(key, value)
    
    def get_service_template(self, service_name: str) -> Optional[Document]:

        """
        Obtiene template específico del servicio
        
        Busca en orden:
        1. specific_service.docx (ej: penetration_testing.docx)
        2. generic_service.docx (fallback)
        3. None (si no existe)
        """
        
        # Normalizar nombre
        normalized = service_name.lower().replace(' ', '_').replace('-', '_')
        
        # Rutas posibles
        specific_path = self.service_templates_dir / f"{normalized}.docx"
        generic_path = self.service_templates_dir / "generic_service.docx"
        
        if specific_path.exists():
            logger.info(f"✅ Cargando template específico: {specific_path}")
            return Document(str(specific_path))
        elif generic_path.exists():
            logger.info(f"⚠️ Usando template genérico para: {service_name}")
            return Document(str(generic_path))
        else:
            logger.warning(f"❌ No existe template para: {service_name}")
            return None
    
    def inject_service_section(self, doc: Document, service_doc: Optional[Document], item: ServiceItem) -> Document:

        """
        Inyecta sección de servicio en documento maestro
        
        Si existe template específico: usa su contenido
        Si no existe: crea sección genérica
        """
        
        if service_doc:
            # Copiar contenido del template del servicio
            self._copy_document_content(doc, service_doc)
        else:
            # Crear sección genérica
            self._create_generic_service_section(doc, item)
        
        return doc
    
    def _copy_document_content(self, target_doc: Document, source_doc: Document):
        """Copia párrafos y tablas de un documento a otro"""
        
        # Copiar párrafos
        for para in source_doc.paragraphs:
            new_para = target_doc.add_paragraph()
            new_para.text = para.text
            new_para.style = para.style
            
            # Copiar formato de runs
            for run in para.runs:
                for new_run in new_para.runs:
                    new_run.font.bold = run.font.bold
                    new_run.font.italic = run.font.italic
                    new_run.font.size = run.font.size
        
        # Copiar tablas
        for table in source_doc.tables:
            new_table = target_doc.add_table(
                rows=len(table.rows),
                cols=len(table.columns)
            )
            new_table.style = table.style
            
            for row_idx, row in enumerate(table.rows):
                for cell_idx, cell in enumerate(row.cells):
                    new_table.rows[row_idx].cells[cell_idx].text = cell.text
    
    def _create_generic_service_section(self, doc: Document, item: ServiceItem):
        """Crea sección de servicio genérica"""
        
        # Encabezado del servicio
        doc.add_heading(item.name, level=2)
        
        # Descripción
        doc.add_paragraph(item.description)
        
        # Tabla de detalles
        detail_table = doc.add_table(rows=3, cols=2)
        detail_table.style = 'Light Grid Accent 1'
        
        cells = detail_table.rows[0].cells
        cells[0].text = "Descripción"
        cells[1].text = item.description
        
        cells = detail_table.rows[1].cells
        cells[0].text = "Horas Estimadas"
        cells[1].text = f"{item.hours}h"
        
        cells = detail_table.rows[2].cells
        cells[0].text = "Tarifa/Hora"
        cells[1].text = f"${item.rate:.2f}"
        
        doc.add_paragraph()
