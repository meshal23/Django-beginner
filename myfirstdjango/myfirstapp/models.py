from django.db import models

# Create your models here.
class Tour(models.Model): #we inherit models.Model provides structured way to define fields and behaviours
    # fields
    # origin country, destination, no of nights, price
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    no_of_nights = models.IntegerField()
    price = models.IntegerField()  

    # string representation of the object created from this class
    def __str__(self):
        return (f"ID: {self.id}\nFrom: {self.
                origin_country}\nTo: {self.
                destination_country}\nNumber Of Nights: {self.
                no_of_nights}\nCost: {self.
                price}")
    

