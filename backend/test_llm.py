
import ollama

# Informations médicales fictives
prompt = """
You are a medical documentation assistant.

Generate a structured medical report using
ONLY the following information:

Patient age: 45
Symptoms: Dry cough and mild fever
Duration: 5 days

Rules:
- Never invent medical information.
- Do not generate a diagnosis.
- Do not prescribe medication.
- Write Not provided for missing information.

Generate a professional medical report.
"""

# Send request to Llama through Ollama
response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Display generated report
print("\n===== GENERATED MEDICAL REPORT =====\n")
print(response["message"]["content"])
