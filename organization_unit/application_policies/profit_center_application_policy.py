from organization_unit.models.profit_center import ProfitCenter
from organization_unit.models.base import BaseModel

class ProfitCenterApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass