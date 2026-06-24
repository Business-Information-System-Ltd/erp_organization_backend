import logging
from django.db import transaction

from organization_unit.repositories.legal_entity_repository import LegalEntityRepository
from organization_unit.domain_policies.legal_entity_domain_policy import LegalEntityDomainPolicy
from organization_unit.application_policies.legal_entity_application_policy import LegalEntityApplicationPolicy
from organization_unit.common.exceptions.exceptions import BusinessValidationError

logger = logging.getLogger("application")


class LegalEntityService:

    def __init__(self):
        self.repo = LegalEntityRepository()
        self.domain_policy = LegalEntityDomainPolicy()
        self.app_policy = LegalEntityApplicationPolicy()

    def create_entity(self, user, data):

        self.app_policy.validate_can_create(user)
        self.domain_policy.validate_create(data)

        if self.repo.exists_by_code(data.get("legal_entity_code")):
            raise BusinessValidationError(
                "Legal entity code already exists",
                code="LEGAL_ENTITY_CODE_EXISTS"
            )

        data["created_by"] = getattr(user, "username", None)

        with transaction.atomic():
            return self.repo.create(data)

    def update_entity(self, user, entity_id, data):

        self.app_policy.validate_can_update(user)
        self.domain_policy.validate_update(data)

        with transaction.atomic():
            entity = self.repo.get_by_id(entity_id)

            if self.repo.exists_by_code(
                data.get("legal_entity_code"),
                exclude_id=entity_id
            ):
                raise BusinessValidationError(
                    "Code already exists",
                    code="LEGAL_ENTITY_CODE_EXISTS"
                )

            return self.repo.update(entity, data)