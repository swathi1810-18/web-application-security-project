Web Application Development and Ethical Hacking

Project Overview

This project focuses on developing a web application and assessing its security in an isolated testing environment.

The application was developed using Python Flask and SQLite. After development, security measures were implemented and the application was assessed using OWASP ZAP.

Objectives

- Develop a functional web application.
- Understand common web application security vulnerabilities.
- Implement security measures to reduce common risks.
- Perform security testing using OWASP ZAP.
- Understand the importance of secure web development.

Application Features

- User registration
- User login and logout
- Search functionality
- Comments functionality
- Password hashing
- Session management

Technologies Used

Technology| Purpose
Python| Programming language
Flask| Web application framework
SQLite| Database
Kali Linux| Security testing environment
VirtualBox| Virtual machine environment
OWASP ZAP| Web application security assessment

Security Measures Implemented

- Password hashing using Werkzeug.
- Parameterized SQL queries.
- CSRF protection using Flask-WTF.
- Jinja2 template autoescaping.
- Session cookie security settings.
- HTTP security headers.

Security Testing

The application was assessed using OWASP ZAP in a local testing environment.

The final automated scan reported:

- Two informational alerts.
- No High-risk alerts.
- No Medium-risk alerts.
- No Low-risk alerts.

These results apply to the tested scope and do not guarantee that the application is completely free from vulnerabilities.

Project Structure

web-security-project/
├── app.py
├── requirements.txt
├── .gitignore
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── search.html
│   └── comments.html
└── static/
    └── style.css

Learning Outcomes

This project provided practical experience in web application development, database integration, secure coding practices and web application security assessment.

Future Scope

- Further security testing.
- Improved application configuration.
- Additional security validation and testing.

---

Project Category: Web Development and Cybersecurity

Status: Development and initial security assessment completed.
