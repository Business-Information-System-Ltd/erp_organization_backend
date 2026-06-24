from organization_unit.repositories.organization_unit_repository import OrganizationUnitRepository
from organization_unit.domain_policies.organization_unit_domain_policy import OrganizationUnitDomainPolicy
from organization_unit.application_policies.organization_unit_application_policy import OrganizationUnitApplicationPolicy


class OrganizationUnitApplicationService:

    def __init__(self):

        self.repository = (
            OrganizationUnitRepository()
        )

        self.domain_policy = (
            OrganizationUnitDomainPolicy()
        )

        self.application_policy = (
            OrganizationUnitApplicationPolicy()
        )