from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Property,Tenant,Lease,Unit

class PropertySerializer(serializers.ModelSerializer):
    image_of_prop_url = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = Property
        fields = ['id', 'name', 'address', 'property_type', 'description', 'image_of_prop', 'image_of_prop_url', 'number_of_unit', 'owner','created_at']
        extra_kwargs = {
            'image_of_prop': {'write_only': True},
        }

    def get_image_of_prop_url(self, obj):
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
    