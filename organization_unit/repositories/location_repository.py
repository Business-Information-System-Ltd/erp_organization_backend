from organization_unit.models import Location

class LocationRepository:
    def create(self, data):
        return Location.objects.create(**data)

    def get_by_code(self, code):
        return Location.objects.filter(location_type_code=code).first()