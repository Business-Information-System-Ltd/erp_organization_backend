from organization_unit.repositories.cost_center_repository import CostCenterRepository
from organization_unit.domain_policies.cost_center_domain_policy import CostCenterDomainPolicy
from organization_unit.application_policies.cost_center_application_policy import CostCenterApplicationPolicy
from django.db import transaction

class CostCenterApplicationService:
    def __init__(self):
        self.repo = CostCenterRepository()
        self.domain_policy = CostCenterDomainPolicy()
        self.app_policy = CostCenterApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, cc_id, data):
        self.app_policy.validate_can_update(user)
        with transaction.atomic():
            instance = self.repo.get_by_id(cc_id)
            self.domain_policy.validate_update(data)
            return self.repo.update(instance, data)