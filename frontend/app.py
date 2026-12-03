
import streamlit as st
import requests
import io
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def create_pdf(report_text):

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "MedicalTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=18,
        alignment=TA_CENTER,
        spaceAfter=20
    )

    body_style = ParagraphStyle(
        "MedicalBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=16,
        spaceAfter=7
    )

    elements = []

    elements.append(
        Paragraph("COMPTE RENDU MÉDICAL", title_style)
    )

    for line in report_text.splitlines():

        if line.strip():
            safe_line = escape(line.strip())

            if line.strip().startswith("#"):
                safe_line = escape(line.strip("# "))

            elements.append(
                Paragraph(safe_line, body_style)
            )

        else:
            elements.append(Spacer(1, 5))

    doc.build(elements)

    buffer.seek(0)

    return buffer.getvalue()

st.set_page_config(
    page_title="Medical AI",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    color: #17365d;
}
.stButton button {
    background-color: #176b87;
    color: white;
    border-radius: 8px;
    width: 100%;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏥 Medical AI")
st.subheader("Intelligent Medical Report Generator")

st.write(
    "Générez automatiquement des comptes rendus médicaux "
    "structurés grâce à l'intelligence artificielle."
)

st.divider()

st.header("👤 Informations du patient")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Nom du patient")
    age = st.number_input("Âge", min_value=0, max_value=120, value=35)

with col2:
    temperature = st.text_input("Température")
    blood_pressure = st.text_input("Tension artérielle")

reason = st.text_area("Motif de consultation")
symptoms = st.text_area("Symptômes")
history = st.text_area("Antécédents médicaux")
allergies = st.text_area("Allergies")
heart_rate = st.text_input("Fréquence cardiaque")
examinations = st.text_area("Examens cliniques")

st.divider()

if st.button("✨ Générer le rapport médical"):

    if not name.strip() or not reason.strip():
        st.warning("Veuillez saisir au minimum le nom et le motif.")

    else:
        patient_information = f"""
Nom : {name}
Âge : {age} ans
Motif : {reason}
Symptômes : {symptoms or "Non renseignés"}
Antécédents : {history or "Non renseignés"}
Allergies : {allergies or "Non renseignées"}
Température : {temperature or "Non renseignée"}
Tension artérielle : {blood_pressure or "Non renseignée"}
Fréquence cardiaque : {heart_rate or "Non renseignée"}
Examens cliniques : {examinations or "Non renseignés"}
"""

        with st.spinner("Génération du rapport en cours..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/generate-report",
                    json={
                        "patient_information": patient_information
                    },
                    timeout=600
                )

                response.raise_for_status()
                result = response.json()
                report = result["medical_report"]

                st.success("Rapport généré avec succès !")
                st.header("📄 Compte rendu médical")
                st.markdown(report)

                # Génération du fichier PDF
                pdf_file = create_pdf(report)

                # Bouton de téléchargement PDF
                st.download_button(
                    label="📄 Télécharger le rapport en PDF",
                    data=pdf_file,
                    file_name="compte_rendu_medical.pdf",
                    mime="application/pdf"
                )

                # Bouton de téléchargement TXT
                st.download_button(
                    label="📥 Télécharger le rapport",
                    data=report,
                    file_name="compte_rendu_medical.txt",
                    mime="text/plain"
                )

                st.caption(
                    "Document généré automatiquement. "
                    "Validation par un professionnel de santé obligatoire."
                )


                st.caption(
                    "Document généré automatiquement. "
                    "Validation par un professionnel de santé obligatoire."
                )

            except requests.exceptions.Timeout:
                st.error("Le serveur a dépassé le délai d'attente.")

            except requests.exceptions.ConnectionError:
                st.error("Impossible de contacter le serveur FastAPI.")

            except requests.exceptions.RequestException as e:
                st.error(f"Erreur : {e}")
