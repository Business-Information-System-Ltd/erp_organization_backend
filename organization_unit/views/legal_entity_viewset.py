from rest_framework import viewsets, status
from rest_framework.response import Response
from ..serializers.legal_entity_serializer import LegalEntityCreateSerializer

from organization_unit.serializers.legal_entity_serializer import (
   
    LegalEntityOutputSerializer
)
from organization_unit.selectors.legal_entity_selector import LegalEntitySelector
from organization_unit.services.legal_entity_service import LegalEntityService
from organization_unit.models import LegalEntityProfile

class LegalEntityViewSet(viewsets.GenericViewSet):
    queryset = LegalEntityProfile.objects.all()
    def get_serializer_class(self):
        if self.action == "create":
            return LegalEntityCreateSerializer
        return LegalEntityOutputSerializer

    def list(self, request):
        filters = request.query_params
        data = LegalEntitySelector().list_entities(filters)

        return Response(data)

    def retrieve(self, request, pk=None):
        data = LegalEntitySelector().get_entity(pk)

        if not data:
            return Response({"error": "Not found"}, status=404)

        return Response(data)

    def create(self, request):
        serializer = LegalEntityCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        entity = LegalEntityService().create_entity(
            user=request.user,
            data=serializer.validated_data
        )

        return Response(
            {"id": entity.id},
            status=status.HTTP_201_CREATED
        )