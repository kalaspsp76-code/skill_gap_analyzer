# Skill Gap Analyzer

A web-based application that helps users identify skill gaps by comparing their current skills with the skills required for a target career or job role.

## Features

* Enter current skills
* Enter required skills for a target role
* Analyze missing skills
* Display skill gaps clearly
* Simple and user-friendly web interface
* Responsive design
* Flask-based backend

## Technologies Used

* **Python**
* **Flask**
* **HTML5**
* **CSS3**
* **Jinja2**

## Project Structure

```text
skill_gap_analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd skill_gap_analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask application:

```bash
python app.py
```

The application will run locally, usually at:

```text
http://127.0.0.1:5000/
```

Open the address in your browser.

## How It Works

1. The user enters their existing skills.
2. The user enters the skills required for their target role.
3. The application compares both skill sets.
4. It identifies the skills that are missing.
5. The missing skills are displayed as the user's skill gaps.

## Example

**Current Skills:**

```text
Python, HTML, CSS
```

**Required Skills:**

```text
Python, HTML, CSS, JavaScript, SQL, Django
```

**Identified Skill Gaps:**

```text
JavaScript
SQL
Django
```

This helps the user understand which skills they should focus on developing.

## Future Improvements

* Add user authentication
* Add multiple career/job roles
* Provide personalized learning recommendations
* Add skill-level tracking
* Store user progress in a database
* Add charts and visual analytics
* Integrate job-market skill data
* Deploy the application online

## Author

**Kala S P**

GitHub: https://github.com/kalaspsp76-code

LinkedIn: https://www.linkedin.com/in/kala-s-p-1b9348341

## License

This project is created for educational and internship purposes.
