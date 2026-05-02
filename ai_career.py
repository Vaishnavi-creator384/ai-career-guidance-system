import tkinter as tk
from tkinter import messagebox

# AI Logic
def suggest_career(marks, interest):
    if interest.lower() == "coding":
        return "Software Developer"
    elif interest.lower() == "data":
        return "Data Analyst"
    elif interest.lower() == "design":
        return "UI/UX Designer"
    else:
        return "General Career"

# Details
def get_details(career):
    data = {
        "Software Developer": {
            "roadmap": "Python → DSA → Projects → Internships",
            "resources": "GeeksforGeeks, LeetCode, YouTube",
            "test": "Solve 5 coding problems daily"
        },
        "Data Analyst": {
            "roadmap": "Excel → SQL → Python → Visualization",
            "resources": "Kaggle, Coursera",
            "test": "Analyze datasets"
        },
        "UI/UX Designer": {
            "roadmap": "Figma → Design → Portfolio",
            "resources": "Dribbble, Behance",
            "test": "Design UI screens"
        }
    }
    return data.get(career, {"roadmap": "-", "resources": "-", "test": "-"})

# Submit
def submit():
    try:
        name = entry_name.get()
        marks = int(entry_marks.get())
        interest = entry_interest.get()
        skills = entry_skills.get()

        career = suggest_career(marks, interest)
        details = get_details(career)

        result_label.config(text=f"""
Name: {name}

Career: {career}

Roadmap:
{details['roadmap']}

Resources:
{details['resources']}

Practice:
{details['test']}

Skills: {skills}

Status: Beginner → Intermediate → Job Ready
""")
    except:
        messagebox.showerror("Error", "Enter valid details")

# GUI
root = tk.Tk()
root.title("AI Career Guidance System")
root.geometry("600x600")
root.configure(bg="#f0f4f8")

# Title
tk.Label(root, text="AI Career Guidance System",
         font=("Arial", 18, "bold"),
         bg="#f0f4f8", fg="#333").pack(pady=10)

# Frame
frame = tk.Frame(root, bg="white", padx=20, pady=20)
frame.pack(pady=10)

def create_input(label):
    tk.Label(frame, text=label, font=("Arial", 10, "bold"), bg="white").pack(anchor="w")
    entry = tk.Entry(frame, width=40)
    entry.pack(pady=5)
    return entry

entry_name = create_input("Enter Name")
entry_marks = create_input("Enter Marks")
entry_interest = create_input("Enter Interest (coding/data/design)")
entry_skills = create_input("Enter Skills")

# Button
tk.Button(root, text="Get Career Guidance",
          font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white",
          padx=10, pady=5,
          command=submit).pack(pady=15)

# Result
result_label = tk.Label(root, text="",
                        bg="#f0f4f8",
                        font=("Arial", 10),
                        justify="left")
result_label.pack()

root.mainloop()