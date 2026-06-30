from organization_unit.models import Country

class CountryRepository:
    def create(self, data):
        """Create a new country."""
        return Country.objects.create(**data)

    def update(self, instance, data):
        """Update country."""
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance