from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary user storage
users = {}

@app.route('/')
def login():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/save_user', methods=['POST'])
def save_user():

    username = request.form['username']
    password = request.form['password']

    users[username] = password

    return redirect('/')


@app.route('/check_login', methods=['POST'])
def check_login():

    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return render_template('index.html')

    return "Invalid Username or Password"


@app.route('/predict', methods=['POST'])
def predict():

    name = request.form['name']
    cgpa = float(request.form['cgpa'])

    subject = request.form['subject']
    skill = request.form['skill']
    interest = request.form['interest']
    workstyle = request.form['workstyle']

    careers = {
        "Software Engineer": 0,
        "Data Scientist": 0,
        "AI Engineer": 0,
        "Doctor": 0,
        "Marketing Manager": 0,
        "Business Analyst": 0,
        "Graphic Designer": 0,
        "Teacher": 0
    }

    # Subject Based
    if subject == "Maths":
        careers["Software Engineer"] += 25
        careers["Data Scientist"] += 25
        careers["AI Engineer"] += 20

    elif subject == "Computer Science":
        careers["Software Engineer"] += 30
        careers["AI Engineer"] += 30

    elif subject == "Biology":
        careers["Doctor"] += 40

    elif subject == "Commerce":
        careers["Business Analyst"] += 30
        careers["Marketing Manager"] += 25

    # Skill Based
    if skill == "Coding":
        careers["Software Engineer"] += 30
        careers["AI Engineer"] += 30
        careers["Data Scientist"] += 25

    elif skill == "Communication":
        careers["Marketing Manager"] += 30
        careers["Teacher"] += 25

    elif skill == "Design":
        careers["Graphic Designer"] += 40

    elif skill == "Problem Solving":
        careers["Data Scientist"] += 20
        careers["Business Analyst"] += 20

    elif skill == "Leadership":
        careers["Marketing Manager"] += 25
        careers["Business Analyst"] += 25

    # Interest Based
    if interest == "Technology":
        careers["Software Engineer"] += 20
        careers["AI Engineer"] += 20

    elif interest == "Healthcare":
        careers["Doctor"] += 30

    elif interest == "Business":
        careers["Marketing Manager"] += 25
        careers["Business Analyst"] += 25

    elif interest == "Creative Arts":
        careers["Graphic Designer"] += 30

    elif interest == "Education":
        careers["Teacher"] += 30

    # Workstyle Based
    if workstyle == "Research":
        careers["Data Scientist"] += 20
        careers["AI Engineer"] += 20

    elif workstyle == "Management":
        careers["Marketing Manager"] += 20
        careers["Business Analyst"] += 20

    elif workstyle == "Teamwork":
        careers["Software Engineer"] += 10
        careers["Marketing Manager"] += 10

    elif workstyle == "Individual":
        careers["Graphic Designer"] += 10
        careers["Data Scientist"] += 10

    # CGPA Bonus
    if cgpa >= 8:
        careers["AI Engineer"] += 10
        careers["Doctor"] += 10
        careers["Data Scientist"] += 10

    # Sort Careers
    sorted_careers = sorted(
        careers.items(),
        key=lambda x: x[1],
        reverse=True
    )

    best_career = sorted_careers[0][0]

    courses = {

        "Software Engineer": [
            "Python",
            "Data Structures",
            "Web Development"
        ],

        "Data Scientist": [
            "Python",
            "Machine Learning",
            "Data Analytics"
        ],

        "AI Engineer": [
            "Python",
            "Deep Learning",
            "Artificial Intelligence"
        ],

        "Doctor": [
            "Biology",
            "Anatomy",
            "Medical Science"
        ],

        "Marketing Manager": [
            "Digital Marketing",
            "SEO",
            "Social Media Marketing"
        ],

        "Business Analyst": [
            "Business Analytics",
            "Excel",
            "Power BI"
        ],

        "Graphic Designer": [
            "Photoshop",
            "Illustrator",
            "UI/UX Design"
        ],

        "Teacher": [
            "Teaching Skills",
            "Communication",
            "Subject Expertise"
        ]
    }

    roadmap = {

        "Software Engineer": [
            "Learn Programming",
            "Build Projects",
            "Learn DSA",
            "Apply for Internships"
        ],

        "Data Scientist": [
            "Learn Python",
            "Learn Statistics",
            "Machine Learning",
            "Build ML Projects"
        ],

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "AI Projects"
        ],

        "Doctor": [
            "NEET Preparation",
            "MBBS",
            "Internship",
            "Specialization"
        ],

        "Marketing Manager": [
            "Marketing Basics",
            "Digital Marketing",
            "Industry Experience",
            "Management Skills"
        ],

        "Business Analyst": [
            "Excel",
            "SQL",
            "Power BI",
            "Business Projects"
        ],

        "Graphic Designer": [
            "Learn Design Tools",
            "Build Portfolio",
            "Freelancing",
            "Professional Projects"
        ],

        "Teacher": [
            "Subject Mastery",
            "Communication Skills",
            "Teaching Practice",
            "Certification"
        ]
    }

    return render_template(
        "result.html",
        name=name,
        career=best_career,
        recommendations=sorted_careers[:3],
        courses=courses[best_career],
        roadmap=roadmap[best_career]
    )


if __name__ == '__main__':
    app.run(debug=True)