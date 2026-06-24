from organization_unit.models.sbu import SBU
from organization_unit.models.base import BaseModel

class SBUApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass