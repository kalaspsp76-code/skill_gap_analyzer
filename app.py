from flask import Flask, render_template, request, redirect, url_for
from PyPDF2 import PdfReader
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from zoneinfo import ZoneInfo
import re


# =========================================================
# FLASK CONFIGURATION
# =========================================================

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# =========================================================
# INDIA TIMEZONE
# =========================================================

INDIA_TZ = ZoneInfo("Asia/Kolkata")


def india_now():
    """Return current date and time in India."""
    return datetime.now(INDIA_TZ)


# =========================================================
# DATABASE MODEL
# =========================================================

class Analysis(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    role = db.Column(
        db.String(200),
        nullable=False
    )

    candidate_skills = db.Column(
        db.Text,
        default=""
    )

    matched_skills = db.Column(
        db.Text,
        default=""
    )

    missing_skills = db.Column(
        db.Text,
        default=""
    )

    match_percentage = db.Column(
        db.Float,
        default=0
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=india_now
    )


# =========================================================
# SKILLS DATABASE
# =========================================================

ALL_SKILLS = [

    "Python",
    "Java",
    "JavaScript",
    "TypeScript",

    "C",
    "C++",
    "C#",

    "HTML",
    "CSS",

    "React",
    "Angular",
    "Vue",

    "Node.js",
    "Express",

    "Django",
    "Flask",
    "FastAPI",

    "Spring",
    "Spring Boot",

    "PHP",
    "Laravel",

    "Ruby",
    "Ruby on Rails",

    "Go",
    "Rust",
    "Kotlin",
    "Swift",

    "SQL",
    "MySQL",
    "PostgreSQL",
    "SQLite",
    "MongoDB",
    "Oracle",
    "Redis",
    "Firebase",

    "AWS",
    "Azure",
    "Google Cloud",

    "Docker",
    "Kubernetes",

    "Git",
    "GitHub",
    "GitLab",

    "REST API",
    "GraphQL",

    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",

    "Pandas",
    "NumPy",
    "Matplotlib",
    "Scikit-learn",

    "TensorFlow",
    "PyTorch",

    "Power BI",
    "Tableau",
    "Excel",

    "Linux",
    "Figma",
    "Bootstrap",
    "Tailwind CSS"
]


# =========================================================
# ROLE-SPECIFIC SKILLS
# =========================================================

ROLE_SKILLS = {

    "Python Developer": [
        "Python",
        "Django",
        "Flask",
        "FastAPI",
        "SQL",
        "Git",
        "REST API"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git",
        "REST API",
        "SQL"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git"
    ],

    "Backend Developer": [
        "Python",
        "Django",
        "Flask",
        "SQL",
        "REST API",
        "Git"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "SQL",
        "Git",
        "REST API"
    ],

    "Data Scientist": [
        "Python",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Scikit-learn",
        "Machine Learning",
        "SQL"
    ],

    "Machine Learning Engineer": [
        "Python",
        "NumPy",
        "Pandas",
        "Scikit-learn",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Tableau",
        "Pandas"
    ],

    "Java Developer": [
        "Java",
        "Spring",
        "Spring Boot",
        "SQL",
        "REST API",
        "Git"
    ]
}


# =========================================================
# LEARNING RESOURCES
# =========================================================

LEARNING_RESOURCES = {

    "Python":
        "Learn Python fundamentals, functions, OOP and modules.",

    "Java":
        "Learn Java fundamentals, OOP, collections and exception handling.",

    "JavaScript":
        "Learn JavaScript ES6+, DOM, events and asynchronous programming.",

    "HTML":
        "Learn semantic HTML and modern page structure.",

    "CSS":
        "Learn Flexbox, Grid, responsive design and modern CSS.",

    "React":
        "Learn React components, props, state, hooks and routing.",

    "Django":
        "Learn Django models, views, templates, forms and REST APIs.",

    "Flask":
        "Learn Flask routing, templates, forms and REST APIs.",

    "FastAPI":
        "Learn FastAPI routing, validation and API development.",

    "SQL":
        "Learn SQL queries, joins, grouping, filtering and database design.",

    "MySQL":
        "Practice relational database design and MySQL queries.",

    "PostgreSQL":
        "Learn PostgreSQL databases, queries and indexing.",

    "Git":
        "Learn Git branching, commits, merging and collaboration.",

    "GitHub":
        "Learn repositories, pull requests, issues and GitHub workflows.",

    "REST API":
        "Learn REST architecture, HTTP methods, JSON and API development.",

    "Machine Learning":
        "Learn supervised and unsupervised machine learning algorithms.",

    "Pandas":
        "Learn DataFrame operations, cleaning, filtering and analysis.",

    "NumPy":
        "Learn arrays, numerical operations and scientific computing.",

    "Power BI":
        "Learn dashboards, Power Query, data modeling and DAX.",

    "Excel":
        "Learn formulas, pivot tables, charts and data analysis.",

    "Docker":
        "Learn containers, images, Dockerfiles and deployment.",

    "AWS":
        "Learn cloud fundamentals, EC2, S3 and deployment basics."
}


# =========================================================
# WORD-BOUNDARY SKILL DETECTION
# =========================================================

def skill_exists(text, skill):

    """
    Detect a skill as a separate word or phrase.

    Examples:

    Java       -> detected only when Java appears separately
    JavaScript -> does NOT trigger Java

    C          -> detected only when C appears separately
    communication -> does NOT trigger C

    SQL        -> does NOT trigger SQLAlchemy
    """

    text = text.lower()
    skill = skill.lower().strip()

    # -----------------------------------------------------
    # C++ and C#
    # -----------------------------------------------------

    if skill in ["c++", "c#"]:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

    # -----------------------------------------------------
    # Node.js
    # -----------------------------------------------------

    elif skill == "node.js":

        pattern = (
            r"(?<![a-z0-9])"
            r"node\.js"
            r"(?![a-z0-9])"
        )

    # -----------------------------------------------------
    # REST API
    # -----------------------------------------------------

    elif skill == "rest api":

        pattern = (
            r"(?<![a-z0-9])"
            r"rest\s+api"
            r"(?![a-z0-9])"
        )

    # -----------------------------------------------------
    # Skills containing spaces
    # -----------------------------------------------------

    elif " " in skill:

        escaped_skill = re.escape(skill)

        escaped_skill = escaped_skill.replace(
            r"\ ",
            r"\s+"
        )

        pattern = (
            r"(?<![a-z0-9])"
            + escaped_skill
            + r"(?![a-z0-9])"
        )

    # -----------------------------------------------------
    # Normal skills
    # -----------------------------------------------------

    else:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

    return re.search(
        pattern,
        text,
        re.IGNORECASE
    ) is not None


# =========================================================
# EXTRACT TEXT FROM PDF
# =========================================================

def extract_pdf_text(pdf_file):

    text = ""

    try:

        reader = PdfReader(pdf_file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    except Exception as e:

        print(
            "PDF extraction error:",
            e
        )

    return text


# =========================================================
# DETECT SKILLS
# =========================================================

def detect_skills(text):

    detected = []

    if not text:
        return detected

    for skill in ALL_SKILLS:

        if skill_exists(
            text,
            skill
        ):

            detected.append(skill)

    return detected


# =========================================================
# DETECT ROLE
# =========================================================

def detect_role(job_description):

    text = job_description.lower()

    role_keywords = [

        (
            "machine learning engineer",
            "Machine Learning Engineer"
        ),

        (
            "full stack developer",
            "Full Stack Developer"
        ),

        (
            "frontend developer",
            "Frontend Developer"
        ),

        (
            "front end developer",
            "Frontend Developer"
        ),

        (
            "backend developer",
            "Backend Developer"
        ),

        (
            "back end developer",
            "Backend Developer"
        ),

        (
            "python developer",
            "Python Developer"
        ),

        (
            "java developer",
            "Java Developer"
        ),

        (
            "data scientist",
            "Data Scientist"
        ),

        (
            "data analyst",
            "Data Analyst"
        ),

        (
            "web developer",
            "Web Developer"
        )
    ]

    for keyword, role in role_keywords:

        if keyword in text:

            return role

    return "Job Description Analysis"


# =========================================================
# GET REQUIRED SKILLS
# =========================================================

def get_required_skills(
    job_description,
    role
):

    required_skills = []

    # -----------------------------------------------------
    # Add predefined role skills
    # -----------------------------------------------------

    if role in ROLE_SKILLS:

        for skill in ROLE_SKILLS[role]:

            if skill not in required_skills:

                required_skills.append(skill)

    # -----------------------------------------------------
    # Detect additional skills from JD
    # -----------------------------------------------------

    detected_from_jd = detect_skills(
        job_description
    )

    for skill in detected_from_jd:

        if skill not in required_skills:

            required_skills.append(skill)

    return required_skills


# =========================================================
# CALCULATE SKILL GAP
# =========================================================

def calculate_skill_gap(
    candidate_skills,
    required_skills
):

    candidate_set = {
        skill.lower(): skill
        for skill in candidate_skills
    }

    matched = []
    missing = []

    for skill in required_skills:

        if skill.lower() in candidate_set:

            matched.append(skill)

        else:

            missing.append(skill)

    if required_skills:

        percentage = round(
            (
                len(matched)
                /
                len(required_skills)
            )
            * 100,
            2
        )

    else:

        percentage = 0

    return (
        matched,
        missing,
        percentage
    )


# =========================================================
# LEARNING PRIORITIES
# =========================================================

def get_learning_priorities(
    missing_skills
):

    priorities = []

    for skill in missing_skills:

        resource = LEARNING_RESOURCES.get(
            skill,
            (
                f"Learn and practice "
                f"{skill} through projects "
                f"and exercises."
            )
        )

        priorities.append({

            "skill": skill,

            "resource": resource

        })

    return priorities


# =========================================================
# HOME / ANALYZER
# =========================================================

@app.route(
    "/",
    methods=["GET", "POST"]
)
def home():

    # =====================================================
    # GET REQUEST
    # =====================================================

    if request.method == "GET":

        return render_template(
            "index.html",
            result=None
        )

    # =====================================================
    # POST REQUEST
    # =====================================================

    resume_file = request.files.get(
        "resume"
    )

    job_description = request.form.get(
        "job_description",
        ""
    ).strip()

    # -----------------------------------------------------
    # Validate resume
    # -----------------------------------------------------

    if (
        not resume_file
        or resume_file.filename == ""
    ):

        return render_template(
            "index.html",
            result=None,
            error="Please upload your resume PDF."
        )

    # -----------------------------------------------------
    # Validate job description
    # -----------------------------------------------------

    if not job_description:

        return render_template(
            "index.html",
            result=None,
            error="Please enter a job description."
        )

    # -----------------------------------------------------
    # Extract PDF text
    # -----------------------------------------------------

    resume_text = extract_pdf_text(
        resume_file
    )

    if not resume_text.strip():

        return render_template(
            "index.html",
            result=None,
            error=(
                "Could not extract text "
                "from the uploaded PDF."
            )
        )

    # -----------------------------------------------------
    # Detect candidate skills
    # -----------------------------------------------------

    candidate_skills = detect_skills(
        resume_text
    )

    # -----------------------------------------------------
    # Detect job role
    # -----------------------------------------------------

    role = detect_role(
        job_description
    )

    # -----------------------------------------------------
    # Get required skills
    # -----------------------------------------------------

    required_skills = get_required_skills(
        job_description,
        role
    )

    # -----------------------------------------------------
    # Calculate skill gap
    # -----------------------------------------------------

    (
        matched_skills,
        missing_skills,
        match_percentage
    ) = calculate_skill_gap(
        candidate_skills,
        required_skills
    )

    # -----------------------------------------------------
    # Learning recommendations
    # -----------------------------------------------------

    learning_priorities = (
        get_learning_priorities(
            missing_skills
        )
    )

    # =====================================================
    # SAVE ANALYSIS
    # =====================================================

    try:

        analysis = Analysis(

            role=role,

            candidate_skills=", ".join(
                candidate_skills
            ),

            matched_skills=", ".join(
                matched_skills
            ),

            missing_skills=", ".join(
                missing_skills
            ),

            match_percentage=(
                match_percentage
            ),

            created_at=india_now()
        )

        db.session.add(
            analysis
        )

        db.session.commit()

    except Exception as e:

        db.session.rollback()

        print(
            "Database error:",
            e
        )

    # =====================================================
    # RESULT
    # =====================================================

    result = {

        "role": role,

        "candidate_skills":
            candidate_skills,

        "required_skills":
            required_skills,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills,

        "match_percentage":
            match_percentage,

        "learning_priorities":
            learning_priorities
    }

    return render_template(
        "index.html",
        result=result
    )


# =========================================================
# ANALYSIS HISTORY
# =========================================================

@app.route("/history")
def history():

    analyses = Analysis.query.order_by(
        Analysis.created_at.desc()
    ).all()

    return render_template(
        "history.html",
        analyses=analyses
    )


# =========================================================
# CLEAR HISTORY
# =========================================================

@app.route("/clear-history")
def clear_history():

    try:

        Analysis.query.delete()

        db.session.commit()

        print(
            "Analysis history cleared successfully."
        )

    except Exception as e:

        db.session.rollback()

        print(
            "Error clearing history:",
            e
        )

    return redirect(
        url_for("history")
    )


# =========================================================
# CREATE DATABASE
# =========================================================

with app.app_context():

    db.create_all()


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )