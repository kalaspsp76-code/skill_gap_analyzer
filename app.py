from flask import Flask, render_template, request
from PyPDF2 import PdfReader
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# SQLite database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Database model for skill gap analysis
class Analysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(100), nullable=False)
    candidate_skills = db.Column(db.Text, nullable=False)
    matching_skills = db.Column(db.Text, nullable=False)
    missing_skills = db.Column(db.Text, nullable=False)
    match_percentage = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# Skills required for different job roles
ROLE_SKILLS = {
    "Python Developer": [
        "Python",
        "SQL",
        "Git",
        "Django",
        "REST API"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "Git",
        "Responsive Design"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Statistics"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "Python",
        "Django",
        "SQL",
        "Git",
        "REST API"
    ]
}


# Learning resources
LEARNING_RESOURCES = {

    "Python": {
        "description": "Learn Python programming and practice with projects.",
        "url": "https://docs.python.org/3/tutorial/"
    },

    "SQL": {
        "description": "Learn SQL queries, databases, joins, and data manipulation.",
        "url": "https://www.w3schools.com/sql/"
    },

    "Git": {
        "description": "Learn Git version control and essential Git commands.",
        "url": "https://git-scm.com/doc"
    },

    "Django": {
        "description": "Learn Django fundamentals and build web applications.",
        "url": "https://docs.djangoproject.com/en/6.1/intro/"
    },

    "REST API": {
        "description": "Learn HTTP methods, JSON, APIs, and API integration.",
        "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP"
    },

    "HTML": {
        "description": "Learn HTML structure, elements, forms, and semantic HTML.",
        "url": "https://developer.mozilla.org/en-US/docs/Web/HTML"
    },

    "CSS": {
        "description": "Learn CSS styling, layouts, Flexbox, Grid, and responsive design.",
        "url": "https://developer.mozilla.org/en-US/docs/Web/CSS"
    },

    "JavaScript": {
        "description": "Learn JavaScript fundamentals, DOM manipulation, and events.",
        "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript"
    },

    "Responsive Design": {
        "description": "Learn responsive layouts and mobile-friendly web design.",
        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development"
    },

    "Excel": {
        "description": "Learn spreadsheets, formulas, charts, and data analysis.",
        "url": "https://support.microsoft.com/excel"
    },

    "Power BI": {
        "description": "Learn Power BI data preparation, visualization, and reporting.",
        "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"
    },

    "Statistics": {
        "description": "Learn statistics, probability, averages, and data interpretation.",
        "url": "https://www.khanacademy.org/math/statistics-probability"
    }
}


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        role = request.form.get("role", "")
        skills_input = request.form.get("skills", "")

        # Read uploaded resume
        resume = request.files.get("resume")

        if resume and resume.filename:
            if resume.filename.lower().endswith(".pdf"):

                reader = PdfReader(resume)

                resume_text = ""

                for page in reader.pages:
                    text = page.extract_text()

                    if text:
                        resume_text += text + "\n"

                # Add resume text to skills input
                skills_input += " " + resume_text

        # Convert user input into a clean list
        user_skills = [
            skill.strip().lower()
            for skill in skills_input.split(",")
            if skill.strip()
        ]

        # Get required skills for selected role
        required_skills = ROLE_SKILLS.get(role, [])

        # Skills user already has
        existing_skills = [
            skill
            for skill in required_skills
            if skill.lower() in user_skills
        ]

        # Skills user is missing
        missing_skills = [
            skill
            for skill in required_skills
            if skill.lower() not in user_skills
        ]

        # Calculate skill match percentage
        if required_skills:
            match_percentage = round(
                (len(existing_skills) / len(required_skills)) * 100
            )
        else:
            match_percentage = 0

        # Create learning recommendations
        priorities = []

        for index, skill in enumerate(missing_skills):

            if index < 2:
                priority = "High"

            elif index < 4:
                priority = "Medium"

            else:
                priority = "Low"

            resource = LEARNING_RESOURCES.get(
                skill,
                {
                    "description": "Practice this skill through projects and tutorials.",
                    "url": "#"
                }
            )

            priorities.append({
                "skill": skill,
                "priority": priority,
                "resource": resource["description"],
                "url": resource["url"]
            })

        # Save analysis to SQLite database
        analysis = Analysis(
            role=role,
            candidate_skills=", ".join(user_skills),
            matching_skills=", ".join(existing_skills),
            missing_skills=", ".join(missing_skills),
            match_percentage=match_percentage
        )

        db.session.add(analysis)
        db.session.commit()

        # Store all results
        result = {
            "role": role,
            "existing_skills": existing_skills,
            "missing_skills": missing_skills,
            "match_percentage": match_percentage,
            "priorities": priorities
        }

    return render_template(
        "index.html",
        result=result
    )

# Analysis history
@app.route("/history")
def history():

    analyses = Analysis.query.order_by(
        Analysis.created_at.desc()
    ).all()

    return render_template(
        "history.html",
        analyses=analyses
    )


# Create database tables
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)