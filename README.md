\# Student Course Management System



\#### Video Demo: https://youtu.be/UG6HjTvcedQ



\## Description



Student Course Management System is a web application developed using Python, Flask, SQLite, HTML, and CSS. The purpose of this project is to provide a simple system for managing students, courses, and enrollments through an easy-to-use web interface.



The project allows users to add new students, view all students, and delete students when necessary. It also provides the ability to add new courses, display the available courses, and remove courses from the database. In addition, students can be enrolled in courses, making it possible to manage the relationship between students and courses in a simple and organized way.



The application was built using the Flask framework because it provides a simple and efficient way to create web applications in Python. Flask handles routing between pages, processes form submissions, and connects the application with the SQLite database.



SQLite was selected as the database because it is lightweight, easy to use, and does not require installing a separate database server. All project data, including students, courses, and enrollments, is stored inside the SQLite database file.



The project contains several files and folders, each with a specific responsibility.



The \*\*app.py\*\* file is the main file of the application. It contains all Flask routes, processes user requests, communicates with the database, and renders HTML templates.



The \*\*database.py\*\* file is responsible for creating the database and its tables if they do not already exist. Separating the database creation logic from the main application makes the project more organized.



The \*\*student\_course.db\*\* file stores all project data permanently, including students, courses, and enrollments.



The \*\*templates\*\* folder contains all HTML pages used by the application. These templates display the different pages of the website, including the home page, students page, courses page, and enrollment page.



The \*\*static/css\*\* folder contains the CSS stylesheet that controls the appearance of the website. It improves readability and provides a clean and organized user interface.



One of the design decisions I made was separating the HTML templates from the Python code. This follows Flask best practices and makes the project easier to maintain. Another decision was using SQLite because it is simple and suitable for a project of this size.



While developing this project, I faced several challenges. The biggest challenge was connecting Flask with SQLite correctly and making sure that data was inserted, displayed, and deleted without errors. Another challenge was organizing the project files and correctly linking HTML templates and CSS files. After testing and debugging, these issues were resolved successfully.



This project helped me practice many programming concepts, including Python programming, Flask web development, database management with SQLite, HTML page structure, CSS styling, routing, form handling, and CRUD operations.



In the future, I would like to improve this project by adding user authentication, search functionality, update features for students and courses, better error handling, and a more responsive user interface for mobile devices.



Overall, this project demonstrates my understanding of Flask, SQLite, HTML, and CSS while building a complete web application that performs real database operations through a clean and user-friendly interface.

