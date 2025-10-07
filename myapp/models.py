from django.db import models


class ExcelData(models.Model):
    column1 = models.CharField(max_length=255)
    column2 = models.CharField(max_length=255)
    column3 = models.CharField(max_length=255)
    column4 = models.CharField(max_length=255)
    column5 = models.CharField(max_length=255)
    column6 = models.CharField(max_length=255)
    column7 = models.CharField(max_length=255)
    column8 = models.IntegerField()

    def __str__(self):
        return self.column1
