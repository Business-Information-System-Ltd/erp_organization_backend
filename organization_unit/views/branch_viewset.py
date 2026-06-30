from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action

from organization_unit.serializers.branch_serializer import (
    BranchCreateSerializer,
    BranchUpdateSerializer,
    BranchOutputSerializer
)
from organization_unit.selectors.branch_selector import BranchSelector
from organization_unit.services.branch_service import BranchApplicationService
from organization_unit.models import Branch


class BranchViewSet(viewsets.GenericViewSet):
    queryset = Branch.objects.all()
    
    def get_serializer_class(self):
        if self.action == "create":
            return BranchCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return BranchUpdateSerializer
        return BranchOutputSerializer
    
    def list(self, request):
        filters = request.query_params
        data = BranchSelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        data = BranchSelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = BranchCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = BranchApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "Branch created successfully"},
            status=status.HTTP_201_CREATED
        )
    
    def update(self, request, pk=None):
        entity = BranchSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = BranchUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = BranchApplicationService().update(
            user=request.user,
            branch_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Branch updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def partial_update(self, request, pk=None):
        entity = BranchSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = BranchUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = BranchApplicationService().update(
            user=request.user,
            branch_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Branch partially updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def destroy(self, request, pk=None):
        entity = BranchSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        BranchApplicationService().delete(request.user, pk)
        return Response(
            {"message": "Branch deleted successfully"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        data = BranchSelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_legal_entity(self, request):
        legal_entity_id = request.query_params.get('legal_entity_id')
        if not legal_entity_id:
            return Response({"error": "legal_entity_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = BranchSelector().get_by_legal_entity(legal_entity_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)