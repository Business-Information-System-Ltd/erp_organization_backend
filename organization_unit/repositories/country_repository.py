from organization_unit.models import Country
from organization_unit.common.exceptions.exceptions import NotFoundError

class CountryRepository:
    def create(self, data):
        return Country.objects.create(**data)

    def get_by_id(self, country_id):
        try:
            return Country.objects.get(id=country_id)
        except Country.DoesNotExist:
            raise NotFoundError("Country not found")

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance