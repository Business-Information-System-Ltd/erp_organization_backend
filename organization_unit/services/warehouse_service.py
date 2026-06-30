from django.db import transaction
from organization_unit.repositories.warehouse_repository import WarehouseRepository
from organization_unit.domain_policies.warehouse_domain_policy import WarehousePolicy
from organization_unit.application_policies.warehouse_application_policy import WarehouseApplicationPolicy

class WarehouseApplicationService:
    def __init__(self):
        self.repo = WarehouseRepository()
        self.domain_policy = WarehousePolicy()
        self.app_policy = WarehouseApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, w_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(w_id)
            return self.repo.update(instance, data)