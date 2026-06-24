
from organization_unit.selectors.cost_center_selector import CostCenterSelector
from organization_unit.services.cost_center_service import CostCenterApplicationService
from organization_unit.serializers.cost_center_serializer import CostCenterCreateSerializer, CostCenterOutputSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response

class CostCenterViewSet(viewsets.GenericViewSet):
    
    
    def get_queryset(self):
        return CostCenterSelector().get_queryset()

    def get_serializer_class(self):
        return CostCenterCreateSerializer if self.action == "create" else CostCenterOutputSerializer

    def list(self, request):
      
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = CostCenterApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)