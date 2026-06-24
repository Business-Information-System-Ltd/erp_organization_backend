from organization_unit.models import ProfitCenter

class ProfitCenterRepository:
    def create(self, data):
        return ProfitCenter.objects.create(**data)

    def get_by_id(self, pc_id):
        return ProfitCenter.objects.select_related("sbu", "branch").get(id=pc_id)

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance