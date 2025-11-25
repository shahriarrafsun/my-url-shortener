from django.db import models
# Create your models here.
import random


class Short_Url(models.Model):
    value = models.BigIntegerField(unique=True)
    url = models.CharField(max_length=300)
    short = models.CharField(max_length=10, unique=True)

    @staticmethod
    def generate_random():
        r = random.randrange(1, 30000000000)
        return r

    @staticmethod
    def generate_url(value):
        chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

        if (value == 0):
            return "0"

        s = ""
        while value > 0:
            s = chars[value % 62]+s
            value //= 62
        return s

    def __str__(self):
        return self.url
