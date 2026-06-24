from organization_unit.models import CostCenter

class CostCenterRepository:
    def create(self, data):
        return CostCenter.objects.create(**data)

    def get_by_id(self, cc_id):
        return CostCenter.objects.select_related("branch").get(id=cc_id)

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance