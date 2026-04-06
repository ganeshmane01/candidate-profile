from flask import Flask, render_template

app = Flask(__name__)
candidate = {
        "name": "Ganesh Mane",
        "title": "Python Developer | Flask Developer | Software Intern",
        "summary": "A strong foundation in Python and Flask...",

        "skills": {
            "backend": ["Python", "Flask"],
            "frontend": ["HTML5", "CSS3", "Bootstrap5", "Google Cloud"],
            "os": ["Windows", "Linux (Ubuntu)"],
            "database": ["MySQL", "SQLite3"],
            "tools": ["Git", "GitHub"],
            "soft": ["Communication", "Teamwork", "Problem-solving"]
        },

        "experience": [
            {
                "role": "Software Intern",
                "company": "TechnoDexterous",
                "link": "https://technodexterous.com",
                "points": [
                    "Working on web applications using Python, Flask, HTML, CSS, Bootstrap, and SQL",
                    "Helping in backend development and database features"
                ]
            }
        ],

        "education": [
            {
                "degree": "BCA - 8.44 CGPA",
                "school": "College Of Computer Science and Information Technology",
                "year": "2021 – 2024"
            }
        ],

        "certificates": [
            {
                "title": "Python Fullstack Internship",
                "organization": "TechnoDexterous",
                "year": "2025",
                "link": "https://technodexterous.com"
            }
        ],

        "projects": [
            {
                "name": "BudgetBuddy",
                "time": "Oct 2025 - Nov 2025",
                "link": "https://github.com/ganeshmane01/budget_buddy",
                "tech": "Python, Flask, MySQL",
                "points": ["Designed responsive UI", "Implemented Flask routes"]
            }
        ],

        "achievements": [
            {
                "title": "Best Intern of the Month",
                "description": "Recognized for outstanding performance in Flask development at TechnoDexterous.",
                "image": "achievement1.jpg"
            },
            {
                "title": "SmartCalc Launch",
                "description": "Successfully deployed a desktop utility tool used by 50+ students.",
                "image": "achievement2.jpg"
            }
        ],

        "contact": {
            "email": "ganeshmane8962@gmail.com",
            "github": "https://github.com/ganeshmane01",
            "linkedin": "https://www.linkedin.com/in/ganesh-mane-141346251"
        }
    }

candidate = {
        "name": "Ganesh Mane",
        "title": "Python Developer | Flask Developer | Software Intern",
        "summary": "A strong foundation in Python and Flask, experienced in building and improving user-friendly web applications. Skilled in HTML, CSS, Git, and database optimization, with a proven ability to collaborate in teams and thrive in fast-paced environments.",

        "skills": {
            "backend": ["Python", "Flask"],
            "frontend": ["HTML5", "CSS3", "Bootstrap5", "Google Cloud"],
            "os": ["Windows", "Linux (Ubuntu)"],
            "database": ["MySQL", "SQLite3"],
            "tools": ["Git", "GitHub"],
            "soft": ["Communication", "Teamwork", "Problem-solving"]
        },

        "experience": [
            {
                "role": "Software Intern",
                "company": "TechnoDexterous",
                "link": "https://technodexterous.com",
                "points": [
                    "Working on web applications using Python, Flask, HTML, CSS, Bootstrap, and SQL",
                    "Helping in backend development and database features",
                    "Building clean, responsive, user-friendly interfaces",
                    "Working on real-time projects in a team environment"
                ]
            }
        ],

        "education": [
            {
                "degree": "BCA - 8.44 CGPA",
                "school": "College Of Computer Science and Information Technology, Latur, Maharashtra",
                "year": "2021 – 2024"
            },
            {
                "degree": "HSC - 76.17%",
                "school": "M. G. M. College Ahmedpur",
                "year": "2020 – 2021"
            },
            {
                "degree": "SSC - 61.40%",
                "school": "Yashwant Vidhyalaya Ahmedpur",
                "year": "2018 – 2019"
            }
        ],
        "certificates": [
            {
                "title": "Python Fullstack Internship",
                "organization": "TechnoDexterous",
                "year": "2025",
                "link": "https://technodexterous.com"
            },
            {
                "title": "Python Programming Certificate",
                "organization": "TechnoDexterous",
                "year": "2024",
                "link": "#"
            },
            {
                "title": "Database Certificate",
                "organization": "TechnoDexterous",
                "year": "2024",
                "link": "#"
            }
        ],
        "projects": [
            {
                "name": "BudgetBuddy – Personal Finance Management Web App",
                "time": "Oct 2025 - Nov 2025",
                "link": "https://github.com/ganeshmane01/budget_buddy",
                "tech": "Python, Flask, MySQL, HTML, CSS, Bootstrap",
                "points": [
                    "Designed responsive UI",
                    "Implemented Flask routes for transactions",
                    "User-friendly interface"
                ]
            },
            {
                "name": "MiniMailer_AI",
                "time": "Nov 2025 - Dec 2025",
                "link": "https://github.com/ganeshmane01/Mini_Mailer_AI",
                "tech": "Python, Flask, REST APIs, OpenAI, Bootstrap5",
                "points": [
                    "Built email sending web app",
                    "SMTP integration",
                    "Secure backend email logic"
                ]
            },
            
            {
                "name": "SmartCalc – Tkinter Desktop App",
                "time": "Jan 2026 - Feb 2026",
                "link": "https://github.com/ganeshmane01/SmartCalc",
                "tech": "Python, Tkinter",
                "points": [
                    "Responsive Tkinter UI",
                    "All calculator operations",
                    "Auto-adjusting grid layout"
                ]
            },
        ],

        "contact": {
            "email": "ganeshmane8962@gmail.com",
            "github": "https://github.com/ganeshmane01",
            "linkedin": "https://www.linkedin.com/in/ganesh-mane-141346251"
        }
        
    }


@app.route('/')
def profile():
    return render_template('profile.html', candidate=candidate)

@app.route('/resume')
def resume_page():
    # candidate data wahi rahega jo pehle tha
    return render_template('resume.html', candidate=candidate)

if __name__ == '__main__':
    app.run(debug=True)