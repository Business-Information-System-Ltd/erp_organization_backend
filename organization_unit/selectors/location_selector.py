from organization_unit.models import Location

class LocationSelector:
    def get_all_locations(self):
        return Location.objects.all()

    def get_location_by_code(self, code):
        return Location.objects.filter(location_type_code=code).first()