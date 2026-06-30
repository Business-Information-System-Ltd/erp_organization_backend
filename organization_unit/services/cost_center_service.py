from organization_unit.repositories.cost_center_repository import CostCenterRepository
from organization_unit.domain_policies.cost_center_domain_policy import CostCenterDomainPolicy
from organization_unit.application_policies.cost_center_application_policy import CostCenterApplicationPolicy
from django.db import transaction
from organization_unit.models import CostCenter

class CostCenterApplicationService:
    @staticmethod
    def create(user, data):
        return CostCenter.objects.create(**data)

    @staticmethod
    def update(user, cost_center_id, data):
        instance = CostCenter.objects.get(id=cost_center_id)
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

    @staticmethod
    def delete(user, cost_center_id):
        instance = CostCenter.objects.get(id=cost_center_id)
        instance.delete()

