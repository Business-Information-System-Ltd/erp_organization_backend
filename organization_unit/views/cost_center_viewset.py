from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action

from organization_unit.serializers.cost_center_serializer import (
    CostCenterCreateSerializer,
    CostCenterUpdateSerializer,
    CostCenterOutputSerializer
)
from organization_unit.selectors.cost_center_selector import CostCenterSelector
from organization_unit.services.cost_center_service import CostCenterApplicationService
from organization_unit.models import CostCenter


class CostCenterViewSet(viewsets.GenericViewSet):
    queryset = CostCenter.objects.all()
    
    def get_serializer_class(self):
        if self.action == "create":
            return CostCenterCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return CostCenterUpdateSerializer
        return CostCenterOutputSerializer
    
    def list(self, request):
        filters = request.query_params
        data = CostCenterSelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        data = CostCenterSelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = CostCenterCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = CostCenterApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "Cost center created successfully"},
            status=status.HTTP_201_CREATED
        )
    
    def update(self, request, pk=None):
        entity = CostCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CostCenterUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = CostCenterApplicationService().update(
            user=request.user,
            cost_center_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Cost center updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def partial_update(self, request, pk=None):
        entity = CostCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CostCenterUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = CostCenterApplicationService().update(
            user=request.user,
            cost_center_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Cost center partially updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def destroy(self, request, pk=None):
        entity = CostCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        CostCenterApplicationService().delete(request.user, pk)
        return Response(
            {"message": "Cost center deleted successfully"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        data = CostCenterSelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_branch(self, request):
        branch_id = request.query_params.get('branch_id')
        if not branch_id:
            return Response({"error": "branch_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = CostCenterSelector().get_by_branch(branch_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_legal_entity(self, request):
        legal_entity_id = request.query_params.get('legal_entity_id')
        if not legal_entity_id:
            return Response({"error": "legal_entity_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = CostCenterSelector().get_by_legal_entity(legal_entity_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)