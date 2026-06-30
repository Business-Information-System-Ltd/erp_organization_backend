
from organization_unit.views.organization_unit_viewset import OrganizationUnitViewSet



from django.urls import path, include
from rest_framework.routers import DefaultRouter

from organization_unit.views.organization_unit_viewset import OrganizationUnitViewSet
from organization_unit.views.department_viewset import DepartmentViewSet
from organization_unit.views.legal_entity_viewset import LegalEntityViewSet
from organization_unit.views.branch_viewset import BranchViewSet
from organization_unit.views.profit_center_viewset import ProfitCenterViewSet
from organization_unit.views.cost_center_viewset import CostCenterViewSet
from organization_unit.views.country_viewset import CountryViewSet
from organization_unit.views.sbu_viewset import SBUViewSet
from organization_unit.views.location_viewset import LocationViewSet
from organization_unit.views.facility_viewset import FacilityViewSet
from organization_unit.views.warehouse_viewset import WarehouseViewSet
from organization_unit.views.storage_location_viewset import StorageLocationViewSet
from organization_unit.views.project_structure_viewset import ProjectStructureViewSet
from organization_unit.views.custodian_viewset import CustodianViewSet

router = DefaultRouter()
router.register(r"units", OrganizationUnitViewSet, basename="organization-units")
router.register(r"departments", DepartmentViewSet, basename="departments")
router.register(r"legal-entities", LegalEntityViewSet, basename="legal-entities")
router.register(r"branches", BranchViewSet, basename="branches")
router.register(r"profit-centers", ProfitCenterViewSet, basename="profit-centers")
router.register(r"cost-centers", CostCenterViewSet, basename="cost-centers")
router.register(r"countries", CountryViewSet, basename="countries")
router.register(r"sbu",SBUViewSet,basename="sbu")
router.register(r"locations", LocationViewSet, basename="locations")
router.register(r"facilities", FacilityViewSet, basename="facilities")
router.register(r"warehouses", WarehouseViewSet, basename="warehouses")
router.register(r"storage-locations", StorageLocationViewSet, basename="storage-locations")
router.register(r"project-structures", ProjectStructureViewSet, basename="project-structures")
router.register(r"custodians", CustodianViewSet, basename="custodians")

urlpatterns = [
    path('', include(router.urls)),
]