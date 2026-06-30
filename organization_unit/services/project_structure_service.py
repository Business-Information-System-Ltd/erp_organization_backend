from django.db import transaction
from organization_unit.repositories.project_structure_repository import ProjectStructureRepository
from organization_unit.domain_policies.project_structure_domain_policy import ProjectStructurePolicy
from organization_unit.application_policies.project_structure_application_policy import ProjectStructureApplicationPolicy

class ProjectStructureApplicationService:
    def __init__(self):
        self.repo = ProjectStructureRepository()
        self.domain_policy = ProjectStructurePolicy()
        self.app_policy = ProjectStructureApplicationPolicy()

    def create(self, user, data):
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, p_id, data):
        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)
        with transaction.atomic():
            instance = self.repo.get_by_id(p_id)
            return self.repo.update(instance, data)