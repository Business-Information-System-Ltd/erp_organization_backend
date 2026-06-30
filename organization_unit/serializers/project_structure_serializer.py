from rest_framework import serializers
from organization_unit.models import ProjectStructure
from organization_unit.models.legal_entity_profile import LegalEntityProfile

class ProjectStructureCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStructure
        fields = '__all__' # Or list specific fields
    
    def create(self, validated_data):
        return ProjectStructure.objects.create(**validated_data)

class ProjectStructureOutputSerializer(serializers.ModelSerializer):
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    
    class Meta:
        model = ProjectStructure
        fields = '__all__'

class ProjectStructureUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStructure
        fields = '__all__'