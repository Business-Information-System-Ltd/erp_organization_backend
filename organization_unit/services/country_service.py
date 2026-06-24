import logging
from django.db import transaction
from organization_unit.repositories.country_repository import CountryRepository
from organization_unit.domain_policies.country_domain_policy import CountryDomainPolicy
from organization_unit.application_policies.country_application_policy import CountryApplicationPolicy

logger = logging.getLogger("application")

class CountryApplicationService:
    def __init__(self):
        self.repo = CountryRepository()
        self.domain_policy = CountryDomainPolicy()
        self.app_policy = CountryApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, country_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(country_id)
            return self.repo.update(instance, data)