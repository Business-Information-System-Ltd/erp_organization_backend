from organization_unit.models.cost_center import CostCenter
from organization_unit.models.base import BaseModel

class CostCenterApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass