from django.db import transaction
from organization_unit.repositories.custodian_repository import CustodianRepository
from organization_unit.domain_policies.custodian_domain_policy import CustodianPolicy
from organization_unit.application_policies.custodian_application_policy import CustodianApplicationPolicy

class CustodianApplicationService:
    def __init__(self):
        self.repo = CustodianRepository()
        self.domain_policy = CustodianPolicy()
        self.app_policy = CustodianApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, c_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(c_id)
            return self.repo.update(instance, data)