from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
   name = models.CharField(max_length=100,unique=True)
   head_of_dept = models.CharField(max_length=100)

   description = models.TextField(blank=True)

   def __str__(self):

       return self.name
   
class course(models.Model):
    SEMESTER_CHOICES = [
        (1,'Semester 1'),
        (2,'Semester 2'),
        (3,'Semester 3'),
        (4,'Semester 4'),
    ]

    # foreign Key links course to Department
    # on_delete=models.CASCADE: If Dept is deleted, delete all its courses (Data Consistency)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='courses'
    )
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10,unique=True)
    semester = models.IntegerField(choices=SEMESTER_CHOICES,default=1)
    credits = models.IntegerField()
    syllabus = models.FileField(
        upload_to=' student/profiles/',
        blank=True,
        null=True
    )
    def __str__(self):
        return f"{self.code}-{self.name}"
    
class student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True,blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    enrollment_date = models.DateField(auto_now_add=True)#set once on creation 
    #Many-to-Many: A student can pick multiple courses
    courses = models.ManyToManyField(course, blank=True)
    profile_pic = models.ImageField(
        upload_to='students/profiles/',
        blank= True,
        null=True
    )
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"