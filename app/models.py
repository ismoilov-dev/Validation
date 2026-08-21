from django.db import models

class Applicant(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=13)
    age = models.IntegerField()
    experience_years = models.IntegerField()
    expected_salary = models.DecimalField(max_digits=10, decimal_places=2)
    github = models.URLField()
    portfolio = models.URLField()
    usmon = models.CharField(max_length=100, null=True, blank=True)
    CV = models.FileField(upload_to='resumes')

    def __str__(self):
        return self.full_name
    