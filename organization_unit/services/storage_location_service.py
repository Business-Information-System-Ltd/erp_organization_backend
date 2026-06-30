from django.db import transaction
from organization_unit.repositories.storage_location_repository import StorageLocationRepository
from organization_unit.domain_policies.storage_location_domain_policy import StorageLocationPolicy
from organization_unit.application_policies.storage_location_application_policy import StorageLocationApplicationPolicy

class StorageLocationApplicationService:
    def __init__(self):
        self.repo = StorageLocationRepository()
        self.domain_policy = StorageLocationPolicy()
        self.app_policy = StorageLocationApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, s_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(s_id)
            return self.repo.update(instance, data)