from django.db import models
from organization_unit.models.base import BaseModel
from organization_unit.constants.constants import OrganizationUnitType

class OrganizationUnit(BaseModel):

    parent_unit = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="children",
        db_column="parent_unit_id"
    )

    legal_entity = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="legal_entity_units",
        db_column="legal_entity_id"
    )

    unit_code = models.CharField(
        max_length=50,
        unique=True
    )

    unit_name = models.CharField(
        max_length=255
    )

    unit_type = models.CharField(
        max_length=50,
        choices=OrganizationUnitType.choices
    )

    is_cost_center = models.BooleanField(default=False)
    is_profit_center = models.BooleanField(default=False)
    is_inventory_storable = models.BooleanField(default=False)
    is_asset_assignable = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

   

    is_effective_from = models.DateTimeField(
        blank=True,
        null=True
    )

    is_effective_to = models.DateTimeField(
        blank=True,
        null=True
    )

    class Meta:
        db_table = 'org_units'

        permissions = [
            ("add_organization_unit", "Can add organization unit"),
            ("change_organization_unit", "Can change organization unit"),
            ("delete_organization_unit", "Can delete organization unit"),
            ("view_organization_unit", "Can view organization unit"),
        ]

    def __str__(self):
        return self.unit_name