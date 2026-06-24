from organization_unit.models.branch import Branch
from organization_unit.models.base import BaseModel

class BranchApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass