from rest_framework import viewsets,permissions

from organization_unit.models import OrganizationUnit
from organization_unit.models import LegalEntityProfile
from organization_unit.serializers.organization_unit_serializers import (
    OrganizationUnitCreateSerializer,
    OrganizationUnitOutputSerializer,
    OrganizationUnitUpdateSerializer,
    OrganizationUnitQuerySerializer
)

class OrganizationUnitViewSet(viewsets.ModelViewSet):
    queryset = OrganizationUnit.objects.all()
    permission_classes = [permissions.AllowAny]

    def get_serializer_class(self):
        if self.action == "create":
            return OrganizationUnitCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return OrganizationUnitUpdateSerializer
        elif self.action == "list":
            return OrganizationUnitQuerySerializer
        return OrganizationUnitOutputSerializer
    