from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User
# Create your models here.

class Item(models.Model):

    def __str__(self):
        return self.item_name
    
    def get_absolute_url(self):
        return reverse("myapp:index")
    
    item_name = models.CharField(max_length=200)
    item_desc = models.CharField(max_length=100)
    item_price = models.IntegerField()
    item_image=models.CharField(max_length=500,default="https://worldfoodtour.co.uk/wp-content/uploads/2013/06/neptune-placeholder-48.jpg")

   