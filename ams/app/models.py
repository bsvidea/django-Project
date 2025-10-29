from django.db import models

# Create your models here.

class Pressure(models.Model):
    modelname=models.CharField(max_length=100)
    inputresistancefrom=models.FloatField(default=0)
    inputresistanceto=models.FloatField(default=0)
    outputresistancefrom=models.FloatField(default=0)
    outputresistanceto=models.FloatField(default=0)
    zeroabsolutefrom=models.FloatField(default=0)
    zeroabsoluteto=models.FloatField(default=0)
    fsofrom=models.FloatField(default=0)
    fsoto=models.FloatField(default=0)
    insulation=models.FloatField(default=0)
    nonlinearity=models.FloatField(default=0)