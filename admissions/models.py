from django.db import models

from accounts.models import User
from courses.models import Course


class Enrollment(models.Model):

    student=models.ForeignKey(User,on_delete=models.CASCADE)

    course=models.ForeignKey(Course,on_delete=models.CASCADE)

    enrollment_date=models.DateField()

    ENROLLMENT_STATUS_CHOICES = (
        ("pending","pending"),
        ("active","active"),
        ("completed","completed"),
        ("canceled","canceled")
    )

    enrollment_status=models.CharField(max_length=200,choices=ENROLLMENT_STATUS_CHOICES,default="pending")

    PAYMENT_STATUS_CHOICES = (
        ("paid","paid"),
        ("unpaid","unpaid"),
        ("pending","pending")
    )

    payment_status = models.CharField(max_length=200,choices=PAYMENT_STATUS_CHOICES,default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)
    