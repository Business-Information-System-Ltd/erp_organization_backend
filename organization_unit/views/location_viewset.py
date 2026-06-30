from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.models import Location  # <-- added import
from organization_unit.selectors.location_selector import LocationSelector
from organization_unit.services.location_service import LocationApplicationService
from organization_unit.serializers.location_serializer import (
    LocationCreateSerializer, LocationOutputSerializer, LocationUpdateSerializer
)

class LocationViewSet(viewsets.GenericViewSet):
    queryset = Location.objects.all()  # <-- added to satisfy browsable API

    def get_serializer_class(self):
        if self.action == "create":
            return LocationCreateSerializer
        if self.action in ["update", "partial_update"]:
            return LocationUpdateSerializer
        return LocationOutputSerializer

    def list(self, request):
        queryset = LocationSelector().get_all_locations()
        return Response(self.get_serializer(queryset, many=True).data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = LocationApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = LocationApplicationService().update(request.user, pk, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_200_OK)