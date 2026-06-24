from organization_unit.common.exceptions.exceptions import (
    NotFoundError,
    ConcurrencyError
)

from organization_unit.models.organization_unit import (
    OrganizationUnit
)


class OrganizationUnitRepository:

    def create(self, data):
        return OrganizationUnit.objects.create(**data)

    def get_by_id(self, unit_id):
        try:
            return OrganizationUnit.objects.select_related(
                "parent_unit",
                "legal_entity"
            ).get(
                organization_unit_id=unit_id
            )
        except OrganizationUnit.DoesNotExist:
            raise NotFoundError(
                "Organization Unit not found."
            )

    def get_by_id_for_update(self, unit_id):
        try:
            return (
                OrganizationUnit.objects
                .select_for_update()
                .select_related(
                    "parent_unit",
                    "legal_entity"
                )
                .get(
                    organization_unit_id=unit_id
                )
            )
        except OrganizationUnit.DoesNotExist:
            raise NotFoundError(
                "Organization Unit not found."
            )

    def exists_by_code(
        self,
        unit_code,
        exclude_id=None
    ):
        qs = OrganizationUnit.objects.filter(
            unit_code=unit_code
        )

        if exclude_id:
            qs = qs.exclude(
                organization_unit_id=exclude_id
            )

        return qs.exists()

    def has_children(self, unit_id):
        return OrganizationUnit.objects.filter(
            parent_unit_id=unit_id
        ).exists()

    def validate_timestamp_lock(
        self,
        unit,
        expected_updated_at
    ):
        if unit.updated_at != expected_updated_at:
            raise ConcurrencyError(
                "Record modified by another user."
            )

    def update(self, unit, data):

        for key, value in data.items():
            setattr(unit, key, value)

        unit.save()

        return unit