# from organization_unit.models import Department

from organization_unit.models import Department

class DepartmentSelector:
    def get_queryset(self):
        return Department.objects.select_related("branch").all()

    def get_by_id(self, department_id):
        try:
            return Department.objects.select_related("branch").get(id=department_id)
        except Department.DoesNotExist:
            return None