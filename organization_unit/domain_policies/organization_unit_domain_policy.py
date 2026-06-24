from organization_unit.common.exceptions.exceptions import (
    BusinessValidationError
)


class OrganizationUnitDomainPolicy:

    def validate_create(self, data):

        if not data.get("unit_name"):
            raise BusinessValidationError(
                "Unit name is required."
            )

    def validate_update(
        self,
        unit,
        data
    ):
        if (
            unit.organization_unit_id ==
            data.get("parent_unit_id")
        ):
            raise BusinessValidationError(
                "Unit cannot be parent of itself."
            )

    def validate_parent_active(
        self,
        parent
    ):
        if parent and not parent.is_active:
            raise BusinessValidationError(
                "Parent unit inactive."
            )

    def validate_no_circular_parent(
        self,
        unit,
        parent
    ):
        current = parent

        while current:

            if (
                current.organization_unit_id ==
                unit.organization_unit_id
            ):
                raise BusinessValidationError(
                    "Circular hierarchy detected."
                )

            current = current.parent_unit