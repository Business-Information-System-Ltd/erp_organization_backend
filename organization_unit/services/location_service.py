from django.db import transaction
from organization_unit.repositories.location_repository import LocationRepository
from organization_unit.domain_policies.location_domain_policy import LocationPolicy
from organization_unit.application_policies.location_application_policy import LocationApplicationPolicy

class LocationApplicationService:
    def __init__(self):
        self.repo = LocationRepository()
        self.domain_policy = LocationPolicy()
        self.app_policy = LocationApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, loc_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(loc_id)
            return self.repo.update(instance, data)