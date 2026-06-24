from organization_unit.repositories.profit_center_repository import ProfitCenterRepository
from organization_unit.domain_policies.profit_center_domain_policy import ProfitCenterDomainPolicy
from organization_unit.application_policies.profit_center_application_policy import ProfitCenterApplicationPolicy
from django.db import transaction

class ProfitCenterApplicationService:
    def __init__(self):
        self.repo = ProfitCenterRepository()
        self.domain_policy = ProfitCenterDomainPolicy()
        self.app_policy = ProfitCenterApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, pc_id, data):
        self.app_policy.validate_can_update(user)
        with transaction.atomic():
            instance = self.repo.get_by_id(pc_id)
            self.domain_policy.validate_update(data)
            return self.repo.update(instance, data)