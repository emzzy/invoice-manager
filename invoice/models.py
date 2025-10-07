from django.db import models


class Supplier(models.Model):
    reference = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    company_number = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Invoice(models.Model):
    number = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date_posted = models.DateField()
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)

    class Meta:
        unique_together = (('number', 'supplier', 'date_posted'),)

    def __str__(self):
        return self.number