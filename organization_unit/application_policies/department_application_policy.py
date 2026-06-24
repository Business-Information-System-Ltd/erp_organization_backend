from organization_unit.models.department import Department
from organization_unit.models.base import BaseModel

class DepartmentApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass