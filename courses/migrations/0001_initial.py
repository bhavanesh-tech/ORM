from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="CourseRegistration",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("student_name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("department", models.CharField(max_length=100)),
                ("course_name", models.CharField(max_length=100)),
                ("semester", models.PositiveSmallIntegerField()),
                ("phone_number", models.CharField(max_length=15)),
                ("registration_date", models.DateField(auto_now_add=True)),
                ("status", models.CharField(default="Registered", max_length=20)),
            ],
        ),
    ]
