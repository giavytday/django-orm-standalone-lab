from django.db import models
from django.utils.timezone import now

# 1. Base User Model
class User(models.Model):
    first_name = models.CharField(null=False, max_length=30, default='john')
    last_name = models.CharField(null=False, max_length=30, default='doe')
    dob = models.DateField(null=True)
    def __str__(self):
        return self.first_name + " " + self.last_name

# 2. Instructor (Inherits from User)
class Instructor(User):
    full_time = models.BooleanField(default=True)
    total_learners = models.IntegerField()
    def __str__(self):
        return "First name: " + self.first_name + ", Last name: " + self.last_name

# 3. Learner (Inherits from User) - MOVED UP HERE
class Learner(User):
    occupation = models.CharField(max_length=20, default='student')
    social_link = models.URLField(max_length=200, null=True)
    def __str__(self):
        return "First name: " + self.first_name + ", Last name: " + self.last_name

# 4. Course Model (Now it can see "Learner" above it)
class Course(models.Model):
    name = models.CharField(null=False, max_length=100, default='online course')
    description = models.CharField(max_length=500)
    instructors = models.ManyToManyField(Instructor)
    # Using 'Enrollment' in quotes allows us to define Enrollment later in the file
    learners = models.ManyToManyField(Learner, through='Enrollment')
    def __str__(self):
        return "Name: " + self.name

# 5. Lesson Model
class Lesson(models.Model):
    title = models.CharField(max_length=200, default="title")
    course = models.ForeignKey(Course, null=True, on_delete=models.CASCADE)
    content = models.TextField()

# 6. Enrollment Model (References both Learner and Course)
class Enrollment(models.Model):
    AUDIT = 'audit'
    HONOR = 'honor'
    COURSE_MODES = [(AUDIT, 'Audit'), (HONOR, 'Honor')]
    learner = models.ForeignKey(Learner, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_enrolled = models.DateField(default=now)
    mode = models.CharField(max_length=5, choices=COURSE_MODES, default=AUDIT)