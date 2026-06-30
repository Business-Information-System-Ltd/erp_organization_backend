# from django.db import models


# class OrganizationUnitType(models.TextChoices):
#     LEGAL_ENTITY = "LEGAL_ENTITY", "Legal Entity"
#     BRANCH = "BRANCH", "Branch"
#     DEPARTMENT = "DEPARTMENT", "Department"
#     SBU = "SBU", "Strategic Business Unit"

#     FACILITY = "FACILITY", "Facility"
#     WAREHOUSE = "WAREHOUSE", "Warehouse"
#     STORAGE_LOCATION = "STORAGE_LOCATION", "Storage Location"

#     PROJECT = "PROJECT", "Project"
#     PROJECT_SITE = "PROJECT_SITE", "Project Site"

#     COST_CENTER = "COST_CENTER", "Cost Center"
#     PROFIT_CENTER = "PROFIT_CENTER", "Profit Center"

#     PHYSICAL_LOCATION = "PHYSICAL_LOCATION", "Physical Location"

#     PROCESS = "PROCESS", "Process"
#     WORKSTATION = "WORKSTATION", "Workstation"


# class OrganizationRelationshipType(models.TextChoices):

#     PARENT_OF = "PARENT_OF", "Parent Of"

#     BELONGS_TO = "BELONGS_TO", "Belongs To"

#     REPORTS_TO = "REPORTS_TO", "Reports To"

#     RESPONSIBLE_FOR = "RESPONSIBLE_FOR", "Responsible For"

#     LOCATED_AT = "LOCATED_AT", "Located At"

#     ASSIGNED_TO = "ASSIGNED_TO", "Assigned To"

#     MANAGED_BY = "MANAGED_BY", "Managed By"

#     SUPPORTS = "SUPPORTS", "Supports"

#     ALLOCATED_TO = "ALLOCATED_TO", "Allocated To"

#     OPERATES_AT = "OPERATES_AT", "Operates At"



# class PhysicalLocationType(models.TextChoices):

#     HEAD_OFFICE = "HEAD_OFFICE", "Head Office"

#     BRANCH_OFFICE = "BRANCH_OFFICE", "Branch Office"

#     ATM_SITE = "ATM_SITE", "ATM Site"

#     VAULT = "VAULT", "Vault"

#     CASH_COUNTER = "CASH_COUNTER", "Cash Counter"

#     DATA_CENTER = "DATA_CENTER", "Data Center"

#     DR_SITE = "DR_SITE", "Disaster Recovery Site"

#     SERVER_ROOM = "SERVER_ROOM", "Server Room"

#     RECORD_ROOM = "RECORD_ROOM", "Record Room"

#     CUSTOMER_SITE = "CUSTOMER_SITE", "Customer Site"

#     PUBLIC_SITE = "PUBLIC_SITE", "Public Site"

#     VENDOR_SITE = "VENDOR_SITE", "Vendor Site"

#     EMPLOYEE_SITE = "EMPLOYEE_SITE", "Employee Site"

#     OFFICE_BUILDING = "OFFICE_BUILDING", "Office Building"

#     MEETING_ROOM = "MEETING_ROOM", "Meeting Room"

#     WAREHOUSE_LOCATION = "WAREHOUSE_LOCATION", "Warehouse Location"

#     FACTORY = "FACTORY", "Factory"

#     STORE = "STORE", "Store"

#     PLANT = "PLANT", "Plant"



# class UnitStatus(models.TextChoices):

#     DRAFT = "DRAFT", "Draft"

#     ACTIVE = "ACTIVE", "Active"

#     INACTIVE = "INACTIVE", "Inactive"

#     CLOSED = "CLOSED", "Closed"

#     SUSPENDED = "SUSPENDED", "Suspended"





# class CustodianType(models.TextChoices):

#     EMPLOYEE = "EMPLOYEE", "Employee"

#     DEPARTMENT = "DEPARTMENT", "Department"

#     BRANCH = "BRANCH", "Branch"

#     PARTNER = "PARTNER", "Partner"

#     VENDOR = "VENDOR", "Vendor"

#     CONTRACTOR = "CONTRACTOR", "Contractor"

#     TEAM = "TEAM", "Team"




# class BranchType(models.TextChoices):

#     HEAD_OFFICE = "HEAD_OFFICE", "Head Office"

#     REGIONAL_OFFICE = "REGIONAL_OFFICE", "Regional Office"

#     BRANCH = "BRANCH", "Branch"

#     SUB_BRANCH = "SUB_BRANCH", "Sub Branch"

#     SERVICE_CENTER = "SERVICE_CENTER", "Service Center"

#     REPRESENTATIVE_OFFICE = "REPRESENTATIVE_OFFICE", "Representative Office"


# class LegalFormType(models.TextChoices):

#     PUBLIC_COMPANY = "PUBLIC_COMPANY", "Public Company"

#     PRIVATE_COMPANY = "PRIVATE_COMPANY", "Private Company"

# class SBUType(models.TextChoices):
    
#     BUSINESS_LINE_1 = "BUSINESS_LINE_1", "Business line 1"
    
#     BUSINESS_LINE_2 = "BUSINESS_LINE_2", "Business line 2"

    
    
# class BranchType(models.TextChoices):
    
#     HEAD_OFFICE = "HEAD_OFFICE", "Head office"
    
#     HEAD_OFFICE_1 = "HEAD_OFFICE_1", "Head office 1"

# class FlagType(models.TextChoices):
    
#     FLAG_1 = "FLAG_1", "Flag 1"
    
#     FLAG_2 = "FLAG_2", "Flag 2"

# class DepartmentFunction(models.TextChoices):
    
#     FUNCTION_1 = "FUNCTION_1", "Function 1"
    
#     FUNCTION_2 = "FUNCTION_2", "Function 2"

# class UnitType(models.TextChoices):
    
#     STORAGE_LOCATION = "STORAGE_LOCATION", "Storage Location"
    
#     DEPARTMENT = "DEPARTMENT", "Department"
    
#     SBU = "SBU", "SBU"   
   




# class FacilityType(models.TextChoices):

#     OFFICE = "OFFICE", "Office"

#     FACTORY = "FACTORY", "Factory"

#     PLANT = "PLANT", "Plant"

#     STORE = "STORE", "Store"

#     DISTRIBUTION_CENTER = "DISTRIBUTION_CENTER", "Distribution Center"

#     SERVICE_CENTER = "SERVICE_CENTER", "Service Center"

#     DATA_CENTER = "DATA_CENTER", "Data Center"



# class WarehouseType(models.TextChoices):

#     MAIN = "MAIN", "Main Warehouse"

#     REGIONAL = "REGIONAL", "Regional Warehouse"

#     PROJECT = "PROJECT", "Project Warehouse"

#     TRANSIT = "TRANSIT", "Transit Warehouse"

#     CONSIGNMENT = "CONSIGNMENT", "Consignment Warehouse"

#     RETURNS = "RETURNS", "Returns Warehouse"


# class StorageLocationType(models.TextChoices):

#     BIN = "BIN", "Bin"

#     RACK = "RACK", "Rack"

#     SHELF = "SHELF", "Shelf"

#     FLOOR = "FLOOR", "Floor"

#     ROOM = "ROOM", "Room"

#     ZONE = "ZONE", "Zone"


# # class ProjectStatus(models.TextChoices):

# #     PLANNED = "PLANNED", "Planned"

# #     ACTIVE = "ACTIVE", "Active"

# #     ON_HOLD = "ON_HOLD", "On Hold"

# #     COMPLETED = "COMPLETED", "Completed"

# #     CANCELLED = "CANCELLED", "Cancelled"
# choices.py

from django.db import models


class OrganizationUnitType(models.TextChoices):
    LEGAL_ENTITY = "LEGAL_ENTITY", "Legal Entity"
    BRANCH = "BRANCH", "Branch"
    DEPARTMENT = "DEPARTMENT", "Department"
    SBU = "SBU", "Strategic Business Unit"
    FACILITY = "FACILITY", "Facility"
    WAREHOUSE = "WAREHOUSE", "Warehouse"
    STORAGE_LOCATION = "STORAGE_LOCATION", "Storage Location"
    PROJECT = "PROJECT", "Project"
    PROJECT_SITE = "PROJECT_SITE", "Project Site"
    COST_CENTER = "COST_CENTER", "Cost Center"
    PROFIT_CENTER = "PROFIT_CENTER", "Profit Center"
    PHYSICAL_LOCATION = "PHYSICAL_LOCATION", "Physical Location"
    PROCESS = "PROCESS", "Process"
    WORKSTATION = "WORKSTATION", "Workstation"


class OrganizationRelationshipType(models.TextChoices):
    PARENT_OF = "PARENT_OF", "Parent Of"
    BELONGS_TO = "BELONGS_TO", "Belongs To"
    REPORTS_TO = "REPORTS_TO", "Reports To"
    RESPONSIBLE_FOR = "RESPONSIBLE_FOR", "Responsible For"
    LOCATED_AT = "LOCATED_AT", "Located At"
    ASSIGNED_TO = "ASSIGNED_TO", "Assigned To"
    MANAGED_BY = "MANAGED_BY", "Managed By"
    SUPPORTS = "SUPPORTS", "Supports"
    ALLOCATED_TO = "ALLOCATED_TO", "Allocated To"
    OPERATES_AT = "OPERATES_AT", "Operates At"


class PhysicalLocationType(models.TextChoices):
    HEAD_OFFICE = "HEAD_OFFICE", "Head Office"
    BRANCH_OFFICE = "BRANCH_OFFICE", "Branch Office"
    ATM_SITE = "ATM_SITE", "ATM Site"
    VAULT = "VAULT", "Vault"
    CASH_COUNTER = "CASH_COUNTER", "Cash Counter"
    DATA_CENTER = "DATA_CENTER", "Data Center"
    DR_SITE = "DR_SITE", "Disaster Recovery Site"
    SERVER_ROOM = "SERVER_ROOM", "Server Room"
    RECORD_ROOM = "RECORD_ROOM", "Record Room"
    CUSTOMER_SITE = "CUSTOMER_SITE", "Customer Site"
    PUBLIC_SITE = "PUBLIC_SITE", "Public Site"
    VENDOR_SITE = "VENDOR_SITE", "Vendor Site"
    EMPLOYEE_SITE = "EMPLOYEE_SITE", "Employee Site"
    OFFICE_BUILDING = "OFFICE_BUILDING", "Office Building"
    MEETING_ROOM = "MEETING_ROOM", "Meeting Room"
    WAREHOUSE_LOCATION = "WAREHOUSE_LOCATION", "Warehouse Location"
    FACTORY = "FACTORY", "Factory"
    STORE = "STORE", "Store"
    PLANT = "PLANT", "Plant"


class UnitStatus(models.TextChoices):
    DRAFT = "DRAFT", "Draft"
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    CLOSED = "CLOSED", "Closed"
    SUSPENDED = "SUSPENDED", "Suspended"


class CustodianType(models.TextChoices):
    EMPLOYEE = "EMPLOYEE", "Employee"
    DEPARTMENT = "DEPARTMENT", "Department"
    BRANCH = "BRANCH", "Branch"
    PARTNER = "PARTNER", "Partner"
    VENDOR = "VENDOR", "Vendor"
    CONTRACTOR = "CONTRACTOR", "Contractor"
    TEAM = "TEAM", "Team"


class BranchType(models.TextChoices):
    HEAD_OFFICE = "HEAD_OFFICE", "Head Office"
    REGIONAL_OFFICE = "REGIONAL_OFFICE", "Regional Office"
    BRANCH = "BRANCH", "Branch"
    SUB_BRANCH = "SUB_BRANCH", "Sub Branch"
    SERVICE_CENTER = "SERVICE_CENTER", "Service Center"
    REPRESENTATIVE_OFFICE = "REPRESENTATIVE_OFFICE", "Representative Office"


class LegalFormType(models.TextChoices):
    PUBLIC_COMPANY = "PUBLIC_COMPANY", "Public Company"
    PRIVATE_COMPANY = "PRIVATE_COMPANY", "Private Company"
    SOLE_PROPRIETORSHIP = "SOLE_PROPRIETORSHIP", "Sole Proprietorship"
    PARTNERSHIP = "PARTNERSHIP", "Partnership"
    NON_PROFIT = "NON_PROFIT", "Non-Profit Organization"


class SBUType(models.TextChoices):
    BUSINESS_LINE_1 = "BUSINESS_LINE_1", "Business Line 1"
    BUSINESS_LINE_2 = "BUSINESS_LINE_2", "Business Line 2"
    BUSINESS_LINE_3 = "BUSINESS_LINE_3", "Business Line 3"
    BUSINESS_LINE_4 = "BUSINESS_LINE_4", "Business Line 4"


class FlagType(models.TextChoices):
    FLAG_1 = "FLAG_1", "Flag 1"
    FLAG_2 = "FLAG_2", "Flag 2"
    FLAG_3 = "FLAG_3", "Flag 3"
    FLAG_4 = "FLAG_4", "Flag 4"


class DepartmentFunction(models.TextChoices):
    FUNCTION_1 = "FUNCTION_1", "Function 1"
    FUNCTION_2 = "FUNCTION_2", "Function 2"
    FUNCTION_3 = "FUNCTION_3", "Function 3"
    FUNCTION_4 = "FUNCTION_4", "Function 4"


class UnitType(models.TextChoices):
    STORAGE_LOCATION = "STORAGE_LOCATION", "Storage Location"
    DEPARTMENT = "DEPARTMENT", "Department"
    SBU = "SBU", "SBU"


class FacilityType(models.TextChoices):
    OFFICE = "OFFICE", "Office"
    FACTORY = "FACTORY", "Factory"
    PLANT = "PLANT", "Plant"
    STORE = "STORE", "Store"
    DISTRIBUTION_CENTER = "DISTRIBUTION_CENTER", "Distribution Center"
    SERVICE_CENTER = "SERVICE_CENTER", "Service Center"
    DATA_CENTER = "DATA_CENTER", "Data Center"
    WAREHOUSE = "WAREHOUSE", "Warehouse"
    WORKSHOP = "WORKSHOP", "Workshop"
    LABORATORY = "LABORATORY", "Laboratory"


class WarehouseType(models.TextChoices):
    MAIN = "MAIN", "Main Warehouse"
    REGIONAL = "REGIONAL", "Regional Warehouse"
    PROJECT = "PROJECT", "Project Warehouse"
    TRANSIT = "TRANSIT", "Transit Warehouse"
    CONSIGNMENT = "CONSIGNMENT", "Consignment Warehouse"
    RETURNS = "RETURNS", "Returns Warehouse"
    IT_ASSET_STORE = "IT_ASSET_STORE", "IT Asset Store"
    RECORD_STORAGE = "RECORD_STORAGE", "Record Storage"
    BANK_CASH_VAULT = "BANK_CASH_VAULT", "Bank Cash Vault"


class StorageLocationType(models.TextChoices):
    BIN = "BIN", "Bin"
    RACK = "RACK", "Rack"
    SHELF = "SHELF", "Shelf"
    FLOOR = "FLOOR", "Floor"
    ROOM = "ROOM", "Room"
    ZONE = "ZONE", "Zone"
    CONTAINER = "CONTAINER", "Container"
    PALLET = "PALLET", "Pallet"
    DRAWER = "DRAWER", "Drawer"
    CABINET = "CABINET", "Cabinet"


class ProjectStatus(models.TextChoices):
    PLANNED = "PLANNED", "Planned"
    ACTIVE = "ACTIVE", "Active"
    ON_HOLD = "ON_HOLD", "On Hold"
    COMPLETED = "COMPLETED", "Completed"
    CANCELLED = "CANCELLED", "Cancelled"
    ARCHIVED = "ARCHIVED", "Archived"
    DRAFT = "DRAFT", "Draft"


class ProjectType(models.TextChoices):
    IT_PROJECT = "IT_PROJECT", "IT Project"
    EXPANSION = "EXPANSION", "Expansion"
    DEVELOPMENT = "DEVELOPMENT", "Development"
    RESEARCH = "RESEARCH", "Research"
    CONSTRUCTION = "CONSTRUCTION", "Construction"
    MAINTENANCE = "MAINTENANCE", "Maintenance"
    UPGRADE = "UPGRADE", "Upgrade"


class LocationCategory(models.TextChoices):
    EXTERNAL_SITE = "EXTERNAL_SITE", "External Site"
    IT_FACILITY = "IT_FACILITY", "IT Facility"
    SECURE_AREA = "SECURE_AREA", "Secure Area"
    INTERNAL_AREA = "INTERNAL_AREA", "Internal Area"


class ValidationSeverity(models.TextChoices):
    ERROR = "ERROR", "Error"
    WARNING = "WARNING", "Warning"
    INFO = "INFO", "Info"


class FacilityStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    MAINTENANCE = "MAINTENANCE", "Under Maintenance"
    CLOSED = "CLOSED", "Closed"
    RENOVATION = "RENOVATION", "Under Renovation"


class WarehouseStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    PENDING = "PENDING", "Pending"
    MAINTENANCE = "MAINTENANCE", "Under Maintenance"
    CLOSED = "CLOSED", "Closed"


class StorageLocationStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    FULL = "FULL", "Full"
    MAINTENANCE = "MAINTENANCE", "Under Maintenance"
    RESERVED = "RESERVED", "Reserved"


class CustodianStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    ON_LEAVE = "ON_LEAVE", "On Leave"
    TRANSFERRED = "TRANSFERRED", "Transferred"
    RESIGNED = "RESIGNED", "Resigned"


class CountryStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"


class DepartmentStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    CLOSED = "CLOSED", "Closed"


class BranchStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    CLOSED = "CLOSED", "Closed"


class SBUStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    PLANNED = "PLANNED", "Planned"


class CostCenterStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"


class ProfitCenterStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"


class LegalEntityStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    INACTIVE = "INACTIVE", "Inactive"
    SUSPENDED = "SUSPENDED", "Suspended"