# profit_center_viewset.py

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action

from organization_unit.serializers.profit_center_serializer import (
    ProfitCenterCreateSerializer,
    ProfitCenterUpdateSerializer,
    ProfitCenterOutputSerializer
)
from organization_unit.selectors.profit_center_selector import ProfitCenterSelector
from organization_unit.services.profit_center_service import ProfitCenterApplicationService
from organization_unit.models import ProfitCenter


class ProfitCenterViewSet(viewsets.GenericViewSet):
    queryset = ProfitCenter.objects.all()
    
    def get_serializer_class(self):
        if self.action == "create":
            return ProfitCenterCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return ProfitCenterUpdateSerializer
        return ProfitCenterOutputSerializer
    
    def list(self, request):
        # ✅ FIX: Only allow specific filter keys to prevent invalid field errors
        # (e.g., branch__departments will be ignored since it's not in this list)
        allowed_filters = [
            'id',
            'profit_center_code',
            'profit_center_name',
            'sbu__id',                      # Filter by SBU ID
            'branch__id',                   # Filter by Branch ID (use this instead of branch__departments)
            'parent_profit_center__id',
            'responsible_unit',
            'manager',
            'is_active'
        ]
        
        # Filter out any query parameters that are not in the allowed list
        filters = {k: v for k, v in request.query_params.items() if k in allowed_filters}
        
        # Get data using the selector with only safe filters
        data = ProfitCenterSelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        data = ProfitCenterSelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = ProfitCenterCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = ProfitCenterApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "Profit center created successfully"},
            status=status.HTTP_201_CREATED
        )
    
    def update(self, request, pk=None):
        entity = ProfitCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProfitCenterUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = ProfitCenterApplicationService().update(
            user=request.user,
            pc_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Profit center updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def partial_update(self, request, pk=None):
        entity = ProfitCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProfitCenterUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = ProfitCenterApplicationService().update(
            user=request.user,
            pc_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Profit center partially updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def destroy(self, request, pk=None):
        entity = ProfitCenterSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        ProfitCenterApplicationService().delete(request.user, pk)
        return Response(
            {"message": "Profit center deleted successfully"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        data = ProfitCenterSelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_sbu(self, request):
        sbu_id = request.query_params.get('sbu_id')
        if not sbu_id:
            return Response({"error": "sbu_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = ProfitCenterSelector().get_by_sbu(sbu_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)