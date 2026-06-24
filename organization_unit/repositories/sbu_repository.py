from organization_unit.models import SBU

class SBURepository:
    def create(self, data):
        return SBU.objects.create(**data)

    def get_by_id(self, sbu_id):
        return SBU.objects.get(id=sbu_id)

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance