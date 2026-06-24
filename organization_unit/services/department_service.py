# from organization_unit.repositories.department_repository import DepartmentRepository
# from organization_unit.domain_policies.department_domain_policy import DepartmentDomainPolicy
# from organization_unit.application_policies.department_application_policy import DepartmentApplicationPolicy
# from django.db import transaction

# class DepartmentApplicationService:
#     def __init__(self):
#         self.repo = DepartmentRepository()
#         self.domain_policy = DepartmentDomainPolicy()
#         self.app_policy = DepartmentApplicationPolicy()

#     def create(self, user, data):
#         self.app_policy.validate_can_create(user)
#         self.domain_policy.validate_create(data)
#         with transaction.atomic():
#             return self.repo.create(data)

#     def update(self, user, dept_id, data):
#         self.app_policy.validate_can_update(user)
#         with transaction.atomic():
#             instance = self.repo.get_by_id(dept_id)
#             # Circular reference check for hierarchy
#             self.domain_policy.validate_hierarchy(instance, data.get("parent_department"))
#             return self.repo.update(instance, data)
from django.db import transaction
from organization_unit.repositories.department_repository import DepartmentRepository
from organization_unit.domain_policies.department_domain_policy import DepartmentDomainPolicy
from organization_unit.application_policies.department_application_policy import DepartmentApplicationPolicy


class DepartmentApplicationService:
    def __init__(self):
        self.repo = DepartmentRepository()
        self.domain_policy = DepartmentDomainPolicy()
        self.app_policy = DepartmentApplicationPolicy()

    def create(self, user, data):
        """
        Create a new department.
        """
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)  # ✅ ဒီ method ရှိရမယ်

        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, department_id, data):
        """
        Update an existing department.
        """
        self.app_policy.validate_can_update(user)

        with transaction.atomic():
            instance = self.repo.get_by_id(department_id)
            self.domain_policy.validate_update(instance, data)
            return self.repo.update(instance, data)