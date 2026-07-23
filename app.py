from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/students")
def students():

    connection = sqlite3.connect("student_course.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    connection.close()

    return render_template("students.html", students=students)
@app.route("/courses")
def courses():

    connection = sqlite3.connect("student_course.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM courses")

    courses = cursor.fetchall()

    connection.close()

    return render_template("courses.html", courses=courses)

@app.route("/enrollments")
def enrollments():

    connection = sqlite3.connect("student_course.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()

    cursor.execute("""
        SELECT enrollments.id,
               students.name,
               courses.course_name
        FROM enrollments
        JOIN students ON enrollments.student_id = students.id
        JOIN courses ON enrollments.course_id = courses.id
    """)

    enrollments = cursor.fetchall()

    connection.close()

    return render_template(
        "enrollments.html",
        students=students,
        courses=courses,
        enrollments=enrollments
    )
@app.route("/add_student", methods=["POST"])
def add_student():
    name = request.form["name"]
    age = request.form["age"]
    email = request.form["email"]

    connection = sqlite3.connect("student_course.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students(name, age, email) VALUES (?, ?, ?)",
        (name, age, email)
    )

    connection.commit()
    connection.close()

    return redirect("/students")
@app.route("/delete_student/<int:id>")
def delete_student(id):

    connection = sqlite3.connect("student_course.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?", (id,))

    connection.commit()
    connection.close()

    return redirect("/students")
@app.route("/add_course", methods=["POST"])
def add_course():

    course_name = request.form["course_name"]
    instructor = request.form["instructor"]
    credit_hours = request.form["credit_hours"]

    connection = sqlite3.connect("student_course.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO courses(course_name, instructor, credit_hours) VALUES (?, ?, ?)",
        (course_name, instructor, credit_hours)
    )

    connection.commit()

    connection.close()

    return redirect("/courses")
@app.route("/delete_course/<int:id>")
def delete_course(id):

    connection = sqlite3.connect("student_course.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM courses WHERE id = ?", (id,))

    connection.commit()
    connection.close()

    return redirect("/courses")
@app.route("/add_enrollment", methods=["POST"])
def add_enrollment():

    student_id = request.form["student_id"]
    course_id = request.form["course_id"]

    connection = sqlite3.connect("student_course.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO enrollments(student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )

    connection.commit()
    connection.close()

    return redirect("/enrollments")
@app.route("/delete_enrollment/<int:id>")
def delete_enrollment(id):

    connection = sqlite3.connect("student_course.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM enrollments WHERE id = ?", (id,))

    connection.commit()
    connection.close()

    return redirect("/enrollments")
if __name__ == "__main__":
    app.run(debug=True)