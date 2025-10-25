from django.db import models


class Course(models.Model):
    course_name = models.CharField(max_length=50)

    def __str__(self):
        return self.course_name


class Books(models.Model):
    book_name = models.CharField(max_length=50)
    author_name = models.CharField(max_length=50)
    course_name = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.book_name


class Student(models.Model):
    stud_name = models.CharField(max_length=50)
    stud_password = models.CharField(max_length=50)
    stud_phno = models.BigIntegerField()
    stud_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    stud_semester = models.IntegerField(default=None)

    def __str__(self):
        return self.stud_name


class Issue_book(models.Model):
    stud_name = models.ForeignKey(Student, on_delete=models.CASCADE)
    book_name = models.ForeignKey(Books, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
