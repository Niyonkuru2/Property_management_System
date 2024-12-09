from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Property,Tenant,Lease,Unit
   
class PropertySerializer(serializers.ModelSerializer):
    image_of_prop = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ['id', 'name', 'address', 'property_type', 'description', 'image_of_prop', 'number_of_unit', 'owner']

    def get_image_of_prop(self, obj):  # Fix method name
        request = self.context.get('request')
        if obj.image_of_prop:
            return request.build_absolute_uri(obj.image_of_prop.url) if request else obj.image_of_prop.url
        return None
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
    