# Ex02 Django ORM Web Application
## Date: 

## AIM
To develop a Django Application to store and retrieve data from a Course Registration database Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
#REGISTER.HTML##

     <!DOCTYPE html>
     <html lang="en">
    <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Course Registration</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f9; margin: 0; padding: 30px; }
        .container { max-width: 520px; margin: auto; background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 12px #0001; }
        h2 { text-align: center; color: #243b55; }
        label { display: block; margin-top: 12px; font-weight: bold; }
        input { width: 100%; box-sizing: border-box; padding: 10px; margin-top: 5px; border: 1px solid #ccc; border-radius: 5px; }
        button { width: 100%; padding: 11px; margin-top: 20px; border: 0; border-radius: 5px; background: #2457a7; color: white; cursor: pointer; }
        a { display: block; text-align: center; margin-top: 16px; color: #2457a7; }
        .messages { color: #176b35; }
    </style>
     </head>
    <body>
        <div class="container">
    <h2>Student Course Registration</h2>
    {% if messages %}
        {% for message in messages %}<p class="messages">{{ message }}</p>{% endfor %}
    {% endif %}
    <form method="POST">
        {% csrf_token %}
        <label for="student_name">Student Name</label>
        <input id="student_name" type="text" name="student_name" maxlength="100" required>

        <label for="email">Email</label>
        <input id="email" type="email" name="email" required>

        <label for="department">Department</label>
        <input id="department" type="text" name="department" maxlength="100" required>

        <label for="course_name">Course Name</label>
        <input id="course_name" type="text" name="course_name" maxlength="100" required>

        <label for="semester">Semester</label>
        <input id="semester" type="number" name="semester" min="1" max="12" required>

        <label for="phone_number">Phone Number</label>
        <input id="phone_number" type="tel" name="phone_number" maxlength="15" required>

        <button type="submit">Register</button>
    </form>
    <a href="{% url 'view_courses' %}">View Registrations</a>
    </div>
    </body>
      </html>
##VIEW_COURSES.HTML

     <!DOCTYPE html>
      <html lang="en">
     <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Registered Students</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f9; padding: 25px; }
        .container { max-width: 1200px; margin: auto; background: white; padding: 24px; border-radius: 10px; overflow-x: auto; }
        h2 { text-align: center; color: #243b55; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #ddd; padding: 10px; text-align: left; }
        th { background: #2457a7; color: white; }
        tr:nth-child(even) { background: #f7f9fc; }
        a { display: inline-block; margin-top: 18px; color: #2457a7; }
    </style>
      </head>
     <body>
    <div class="container">
    <h2>Course Registration Details</h2>
    <p>Total registrations: {{ students|length }}</p>
    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Student Name</th>
                <th>Email</th>
                <th>Department</th>
                <th>Course</th>
                <th>Semester</th>
                <th>Phone Number</th>
                <th>Registration Date</th>
                <th>Status</th>
            </tr>
        </thead>
        <tbody>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.student_name }}</td>
                <td>{{ student.email }}</td>
                <td>{{ student.department }}</td>
                <td>{{ student.course_name }}</td>
                <td>{{ student.semester }}</td>
                <td>{{ student.phone_number }}</td>
                <td>{{ student.registration_date }}</td>
                <td>{{ student.status }}</td>
            </tr>
            {% empty %}
            <tr><td colspan="9">No registrations found.</td></tr>
            {% endfor %}
        </tbody>
    </table>
    <a href="{% url 'register_course' %}">Add New Registration</a>
    </div>
    </body>
     </html>



## OUTPUT
<img width="1198" height="927" alt="Screenshot 2026-12-07 160152" src="https://github.com/user-attachments/assets/45fa6b2c-0e92-4d7a-88a7-6ab408282e71" />


<img width="1197" height="837" alt="Screenshot 2026-12-07 160118" src="https://github.com/user-attachments/assets/ec9e4942-aa8f-462c-ba89-ff4504cbeebf" />



## RESULT
Thus the program for creating vehicle service Database using ORM hss been executed successfully.
