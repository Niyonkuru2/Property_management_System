from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField

# property model
class Property(models.Model):
    Property_types =[
      ('appartment','Appartment'),
      ('house','House'),
      ('commercial','Commercial')
    ]
    name = models.CharField(max_length=255)
    address = models.TextField()
    property_type= models.CharField(max_length=20,choices=Property_types)
    description = models.TextField(null=True,blank=True)
    number_of_unit = models.PositiveIntegerField()
    owner = models.ForeignKey(User,related_name='property',on_delete=models.CASCADE,null=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    class Meta:
        ordering = ('name',)
        verbose_name_plural ='Properties'
    def __str__(self):
        return self.name
# PropertyImage
class PropertyImage(models.Model):
    property = models.ForeignKey(Property, related_name='images', on_delete=models.CASCADE)
    image = CloudinaryField('image_of_prop', blank=True, null=True)

    def __str__(self):
        return f"Image for {self.property.name}"


#unit model
class Unit(models.Model):
    property = models.ForeignKey(Property,related_name='units',on_delete=models.CASCADE)
    unit_number = models.PositiveIntegerField()
    bedroom = models.PositiveIntegerField()
    bathrom = models.PositiveIntegerField()
    rent = models.DecimalField(max_digits=8,decimal_places=2)
    is_Available = models.BooleanField(default=True)

    def __str__(self):
         return f'{self.property.name} - Unit {self.unit_number}'

# Tenant model

class Tenant (models.Model):
    user = models.ForeignKey(User, related_name='tenant', on_delete=models.CASCADE, null=True)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return f"Tenant: {self.user}" 
# Lease Model

class Lease(models.Model):
    tenant = models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    unit = models.ForeignKey(Unit,on_delete=models.CASCADE,null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    rent_Ammount = models.DecimalField(max_digits=8,decimal_places=2)
    def __str__(self):
        return f'Lease for {self.tenant.username} - Unit {self.unit.unit_number}'
