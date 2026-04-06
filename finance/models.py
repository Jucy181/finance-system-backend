from django.db import models


# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=[
            ('viewer', 'Viewer'),
            ('analyst', 'Analyst'),
            ('admin', 'Admin'),
        ],
        default='viewer'
    )

    def __str__(self):
        return self.name


class Transaction(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(
        max_length=10,
        choices=[
            ('income', 'Income'),
            ('expense', 'Expense'),
        ]
    )

    category = models.CharField(max_length=50)
    date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.name} - {self.amount}"
