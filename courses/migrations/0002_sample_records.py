from django.db import migrations

def add_sample_records(apps, schema_editor):
    CourseRegistration = apps.get_model("courses", "CourseRegistration")
    records = [
        ("Arun Kumar", "arun@gmail.com", "CSE", "Python", 3, "9876543210"),
        ("Priya", "priya@gmail.com", "AIML", "Machine Learning", 4, "9876543211"),
        ("Rahul", "rahul@gmail.com", "IT", "Web Development", 2, "9876543212"),
        ("Divya", "divya@gmail.com", "ECE", "Data Science", 3, "9876543213"),
        ("Karthik", "karthik@gmail.com", "CSE", "Django", 5, "9876543214"),
        ("Sneha", "sneha@gmail.com", "AIML", "Python", 4, "9876543215"),
        ("Vijay", "vijay@gmail.com", "IT", "Java", 2, "9876543216"),
        ("Meena", "meena@gmail.com", "CSE", "Database Management", 6, "9876543217"),
        ("Ajith", "ajith@gmail.com", "ECE", "Web Development", 3, "9876543218"),
        ("Ramya", "ramya@gmail.com", "AIML", "Machine Learning", 5, "9876543219"),
    ]
    CourseRegistration.objects.bulk_create([
        CourseRegistration(
            student_name=name,
            email=email,
            department=department,
            course_name=course,
            semester=semester,
            phone_number=phone,
        )
        for name, email, department, course, semester, phone in records
    ])

def remove_sample_records(apps, schema_editor):
    CourseRegistration = apps.get_model("courses", "CourseRegistration")
    emails = [
        "arun@gmail.com", "priya@gmail.com", "rahul@gmail.com",
        "divya@gmail.com", "karthik@gmail.com", "sneha@gmail.com",
        "vijay@gmail.com", "meena@gmail.com", "ajith@gmail.com",
        "ramya@gmail.com",
    ]
    CourseRegistration.objects.filter(email__in=emails).delete()

class Migration(migrations.Migration):
    dependencies = [("courses", "0001_initial")]
    operations = [
        migrations.RunPython(add_sample_records, remove_sample_records),
    ]
