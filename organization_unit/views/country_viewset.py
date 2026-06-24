
from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.country_selector import CountrySelector
from organization_unit.services.country_service import CountryApplicationService
from organization_unit.serializers.country_serializer import CountryCreateSerializer, CountryOutputSerializer

class CountryViewSet(viewsets.GenericViewSet):
    
    def get_queryset(self):
    
        return CountrySelector().list_active()

    def get_serializer_class(self):
        return CountryCreateSerializer if self.action == "create" else CountryOutputSerializer

    def list(self, request):
       
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = CountryApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)