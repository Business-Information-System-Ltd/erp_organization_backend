from organization_unit.repositories.sbu_repository import SBURepository
from organization_unit.domain_policies.sbu_domain_policy import SBUDomainPolicy
from organization_unit.application_policies.sbu_application_policy import SBUApplicationPolicy
from django.db import transaction

class SBUApplicationService:
    def __init__(self):
        self.repo = SBURepository()
        self.domain_policy = SBUDomainPolicy()
        self.app_policy = SBUApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, sbu_id, data):
        self.app_policy.validate_can_update(user)
        with transaction.atomic():
            instance = self.repo.get_by_id(sbu_id)
            self.domain_policy.validate_update(data)
            return self.repo.update(instance, data)