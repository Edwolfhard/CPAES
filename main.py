# main.py
# Career Path Advisor Expert System (CPAES) - Improved Interface

import tkinter as tk
from tkinter import ttk, messagebox

from inference_engine import forward_chaining
from explanation import generate_explanation


# =============================
# MAIN WINDOW
# =============================
root = tk.Tk()
root.title("Career Path Advisor Expert System (CPAES)")
root.geometry("620x620")
root.configure(bg="#f4f6f8")


# =============================
# VARIABLES
# =============================
interest_var = tk.StringVar()
skill_var = tk.StringVar()
education_var = tk.StringVar()
environment_var = tk.StringVar()
personality_var = tk.StringVar()
value_var = tk.StringVar()


# =============================
# TITLE SECTION
# =============================
title_frame = tk.Frame(root, bg="#f4f6f8")
title_frame.pack(pady=20)

tk.Label(
    title_frame,
    text="Career Path Advisor Expert System",
    font=("Segoe UI", 18, "bold"),
    bg="#f4f6f8"
).pack()

tk.Label(
    title_frame,
    text="Rule-Based Career Recommendation System",
    font=("Segoe UI", 10),
    fg="gray",
    bg="#f4f6f8"
).pack()


# =============================
# MAIN CARD
# =============================
card = tk.Frame(root, bg="white", bd=1, relief="solid")
card.pack(padx=30, pady=20, fill="both", expand=True)


# =============================
# FORM SECTION TITLE
# =============================
tk.Label(
    card,
    text="User Profile & Preferences",
    font=("Segoe UI", 12, "bold"),
    bg="white"
).pack(pady=15)


# =============================
# FORM FRAME
# =============================
form = tk.Frame(card, bg="white")
form.pack(padx=20)


fields = [
    ("Interest", interest_var, [
        "Technology", "Programming", "Cybersecurity", "Design", "Business",
        "Office Admin", "Business strategy", "Healthcare", "Science", "Nursing",
        "Graphic Design", "Animation / Digital Media", "Engineering", "Mechanical",
        "Engineering project work", "Teaching kids", "Teaching", "Education",
        "Community service", "Government / Public sector"
    ]),

    ("Skill Level", skill_var, ["Beginner", "Intermediate", "Advanced"]),

    ("Education", education_var, [
        "Diploma (IT / CS / Networking)",
        "Diploma (IT)",
        "Degree (Cybersecurity / CS)",
        "Diploma (Multimedia / IT / Design)",
        "Diploma (Business / Marketing)",
        "Diploma (Office Management / Business)",
        "Degree (Business / Economics / IT)",
        "Diploma (Medical Assistant / Allied Health)",
        "Diploma (Medical Lab Technology)",
        "Degree (Nursing)",
        "Diploma (Design / Multimedia)",
        "Diploma (Multimedia / Creative Tech)",
        "Diploma (Mechanical / Electrical / Mechatronics)",
        "Diploma (Mechanical Engineering)",
        "Degree (Engineering)",
        "Diploma (Early Childhood Education)",
        "Diploma (Education / TESL / related)",
        "Degree (Education / TESL / Science / Math)",
        "Diploma or Degree (Social Work / Community Studies)",
        "Degree (Public Admin / Management)"
    ]),

    ("Work Environment", environment_var, [
        "Office", "Hybrid", "High-security", "Flexible", "Customer-facing",
        "Corporate", "Hospital", "Laboratory", "Studio", "Agency", "Industrial",
        "Factory", "Preschool", "School", "Community centre", "Government office"
    ]),

    ("Personality", personality_var, [
        "Patient & analytical", "Problem-solving", "Detail-oriented", "Creative",
        "Friendly", "Organized", "Analytical", "Caring", "Patient", "Tech-savvy",
        "Hands-on", "Logical", "Responsible", "Empathetic"
    ]),

    ("Work Value", value_var, [
        "Job stability", "Career growth", "Stability", "Creativity", "Interaction",
        "High salary", "Helping people", "Structure", "High responsibility",
        "Innovation", "Practical work", "Service", "Community impact",
        "Structured routine", "Helping others", "Job security"
    ])
]


# =============================
# BUILD FORM
# =============================
for i, (label, var, options) in enumerate(fields):
    tk.Label(
        form,
        text=label,
        anchor="w",
        width=18,
        bg="white",
        font=("Segoe UI", 10)
    ).grid(row=i, column=0, padx=10, pady=8, sticky="w")

    combo = ttk.Combobox(
        form,
        textvariable=var,
        values=options,
        state="readonly",
        width=32
    )
    combo.grid(row=i, column=1, pady=8)
    combo.current(0)


# =============================
# BUTTON SECTION
# =============================
def submit():
    user_facts = {
        "interest": interest_var.get(),
        "skill": skill_var.get(),
        "education": education_var.get(),
        "environment": environment_var.get(),
        "personality": personality_var.get(),
        "value": value_var.get()
    }

    results = forward_chaining(user_facts)

    if results:
        explanation = generate_explanation(results[0], user_facts)
        messagebox.showinfo("Career Recommendation", explanation)
    else:
        messagebox.showwarning("No Match", "No suitable career found.")


ttk.Button(
    card,
    text="Get Career Recommendation",
    command=submit
).pack(pady=25)


# =============================
# FOOTER
# =============================
tk.Label(
    root,
    text="CPAES • Expert System & Knowledge Engineering",
    font=("Segoe UI", 9),
    fg="gray",
    bg="#f4f6f8"
).pack(pady=10)


# =============================
# START APP
# =============================
root.mainloop()
