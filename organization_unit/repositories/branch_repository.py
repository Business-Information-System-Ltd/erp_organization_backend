from organization_unit.models import Branch
from organization_unit.common.exceptions.exceptions import NotFoundError

class BranchRepository:
    def create(self, data):
        return Branch.objects.create(**data)

    def get_by_id(self, branch_id):
        return Branch.objects.select_related("country").get(id=branch_id)
    
    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance