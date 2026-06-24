# from organization_unit.repositories.branch_repository import BranchRepository
# from organization_unit.domain_policies.branch_domain_policy import BranchDomainPolicy
# from organization_unit.application_policies.branch_application_policy import BranchApplicationPolicy
# from django.db import transaction

# class BranchApplicationService:
#     def __init__(self):
#         self.repo = BranchRepository()
#         self.domain_policy = BranchDomainPolicy()
#         self.app_policy = BranchApplicationPolicy()

#     def create(self, user, data):
#         self.app_policy.validate_can_create(user)
#         self.domain_policy.validate_create(data)
#         with transaction.atomic():
#             return self.repo.create(data)

#     def update(self, user, branch_id, data):
#         self.app_policy.validate_can_update(user)
#         with transaction.atomic():
#             instance = self.repo.get_by_id(branch_id)
#             self.domain_policy.validate_update(instance, data)
#             return self.repo.update(instance, data)
from django.db import transaction
from organization_unit.repositories.branch_repository import BranchRepository
from organization_unit.domain_policies.branch_domain_policy import BranchDomainPolicy
from organization_unit.application_policies.branch_application_policy import BranchApplicationPolicy


class BranchApplicationService:
    def __init__(self):
        self.repo = BranchRepository()
        self.domain_policy = BranchDomainPolicy()
        self.app_policy = BranchApplicationPolicy()

    def create(self, user, data):
        """
        Create a new branch.
        - `data` is already validated by the serializer.
        - Only fields that exist in Branch model are passed.
        """
        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)

        # ✅ လုံခြုံမှုအတွက် data ကို ထပ်မပြင်ပါနဲ့
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, branch_id, data):
        """
        Update an existing branch.
        """
        self.app_policy.validate_can_update(user)

        with transaction.atomic():
            instance = self.repo.get_by_id(branch_id)
            self.domain_policy.validate_update(instance, data)
            return self.repo.update(instance, data)