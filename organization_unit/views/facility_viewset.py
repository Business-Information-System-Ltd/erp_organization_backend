from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.models import Facility
from organization_unit.selectors.facility_selector import FacilitySelector
from organization_unit.services.facility_service import FacilityApplicationService

from rest_framework.decorators import action

from organization_unit.serializers.facility_serializer import (
    FacilityCreateSerializer,
    FacilityUpdateSerializer,
    FacilityOutputSerializer
)



class FacilityViewSet(viewsets.GenericViewSet):
    queryset = Facility.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return FacilityCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return FacilityUpdateSerializer
        return FacilityOutputSerializer

    def list(self, request):
        filters = request.query_params
        data = FacilitySelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        data = FacilitySelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)

    def create(self, request):
        serializer = FacilityCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = FacilityApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "Facility created successfully"},
            status=status.HTTP_201_CREATED
        )

    def update(self, request, pk=None):
        entity = FacilitySelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = FacilityUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = FacilityApplicationService().update(
            user=request.user,
            f_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Facility updated successfully"},
            status=status.HTTP_200_OK
        )

    def partial_update(self, request, pk=None):
        entity = FacilitySelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = FacilityUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = FacilityApplicationService().update(
            user=request.user,
            f_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Facility partially updated successfully"},
            status=status.HTTP_200_OK
        )

    def destroy(self, request, pk=None):
        entity = FacilitySelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        FacilityApplicationService().delete(request.user, pk)
        return Response(
            {"message": "Facility deleted successfully"},
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'])
    def active(self, request):
        data = FacilitySelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_branch(self, request):
        branch_id = request.query_params.get('branch_id')
        if not branch_id:
            return Response({"error": "branch_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = FacilitySelector().get_by_branch(branch_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_legal_entity(self, request):
        legal_entity_id = request.query_params.get('legal_entity_id')
        if not legal_entity_id:
            return Response({"error": "legal_entity_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = FacilitySelector().get_by_legal_entity(legal_entity_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def inventory(self, request):
        data = FacilitySelector().get_queryset().filter(is_inventory=True, is_active=True)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)