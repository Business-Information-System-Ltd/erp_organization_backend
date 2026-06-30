from organization_unit.models import Facility

class FacilityRepository:
    def get_queryset(self):
        return Facility.objects.select_related('branch', 'legal_entity').all()

    def get_by_id(self, facility_id):
        try:
            return self.get_queryset().get(id=facility_id)
        except Facility.DoesNotExist:
            return None

    def create(self, data):
        return Facility.objects.create(**data)

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

    def delete(self, facility_id):
        instance = self.get_by_id(facility_id)
        if instance:
            instance.delete()
            return True
        return False