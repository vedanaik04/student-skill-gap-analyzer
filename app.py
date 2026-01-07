from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    name = request.form["name"]
    skills = request.form["skills"]
    role = request.form["role"]

    user_skills = [skill.strip().lower() for skill in skills.split(",")]

    # ✅ Job roles with technical + professional skills
    job_roles = {
        "Python Developer": [
            "python", "flask", "django", "sql",
            "communication", "problem solving"
        ],

        "Web Developer": [
            "html", "css", "javascript", "react",
            "communication", "aptitude"
        ],

        "Data Analyst": [
            "python", "sql", "excel", "power bi",
            "aptitude", "problem solving"
        ],

        "Backend Developer": [
            "python", "flask", "django", "api", "sql",
            "communication"
        ],

        "Software Engineer (Fresher)": [
            "python", "data structures", "algorithms",
            "aptitude", "communication"
        ]
    }

    # ✅ Learning links (FIXED Power BI + added soft skills)
    learning_links = {
        "python": "https://www.python.org",
        "flask": "https://flask.palletsprojects.com/",
        "django": "https://www.djangoproject.com/",
        "sql": "https://www.w3schools.com/sql/",
        "html": "https://www.w3schools.com/html/",
        "css": "https://www.w3schools.com/css/",
        "javascript": "https://www.w3schools.com/js/",
        "react": "https://react.dev/",
        "excel": "https://www.w3schools.com/excel/",
        "power bi": "https://learn.microsoft.com/en-us/power-bi/",
        "api": "https://www.postman.com/learn/",
        "data structures": "https://www.geeksforgeeks.org/data-structures/",
        "algorithms": "https://www.geeksforgeeks.org/fundamentals-of-algorithms/",
        "communication": "https://www.coursera.org/courses?query=communication%20skills",
        "aptitude": "https://www.indiabix.com/aptitude/questions-and-answers/",
        "problem solving": "https://www.hackerrank.com/domains/tutorials/10-days-of-javascript"
    }

    required_skills = job_roles.get(role, [])

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in user_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_skills = len(required_skills)
    readiness = int((len(matched_skills) / total_skills) * 100) if total_skills > 0 else 0

    recommendations = {
        skill: learning_links.get(skill, "#")
        for skill in missing_skills
    }

    return render_template(
        "result.html",
        name=name,
        role=role,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        readiness=readiness,
        recommendations=recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)
