from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Property,Tenant,Lease,Unit
   
class PropertySerializer(serializers.ModelSerializer):
    image_of_prop = serializers.CharField(required=False)

    class Meta:
        model = Property
        fields = ['id', 'name', 'address', 'property_type', 'description', 'image_of_prop', 'number_of_unit', 'owner']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if instance.image_of_prop:
            representation['image_of_prop'] = instance.image_of_prop.url

        return representation
class UnitSerializer(serializers.ModelSerializer):
    property = serializers.PrimaryKeyRelatedField(queryset=Property.objects.all())
    class Meta:
        model=Unit
        fields=['id','property','unit_number','bedroom','bathrom','rent']

class TenantSerializer(serializers.ModelSerializer):
    class Meta:
        model=Tenant
        fields=['id','user','phone_number']

class LeaseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Lease
        fields=['id','unit','tenant','start_date','end_date','rent_Ammount']
    