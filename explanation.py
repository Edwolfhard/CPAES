# explanation.py
# This file explains why a career is recommended

def generate_explanation(career, user_facts):
    explanation = f"Recommended Career: {career}\n\n"
    explanation += "This recommendation is based on the following factors:\n"

    for key, value in user_facts.items():
        explanation += f"- {key.replace('_', ' ').title()}: {value}\n"

    explanation += "\nAll these attributes match the expert rules stored in the system."
    return explanation
