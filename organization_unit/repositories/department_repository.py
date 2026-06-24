
from organization_unit.models import Department
from organization_unit.common.exceptions.exceptions import NotFoundError

class DepartmentRepository:
    def create(self, data):
        return Department.objects.create(**data)

    def get_by_id(self, department_id):
        try:
            return Department.objects.select_related("branch").get(id=department_id)
        except Department.DoesNotExist:
            raise NotFoundError("Department not found")

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance