# from organization_unit.common.exceptions.exceptions import (
#     BusinessValidationError
# )
# import re 
# class SBUDomainPolicy:
#     def validate_create(self, data):
        
#         if not data.get("sbu_code"):
#             raise BusinessValidationError("SBU code is required.")
# organization_unit/domain_policies/sbu_domain_policy.py
from organization_unit.common.exceptions.exceptions import BusinessValidationError

class SBUDomainPolicy:
    def validate_create(self, data):
        """SBU creation validation"""
        # Required fields check
        if not data.get('sbu_code'):
            raise BusinessValidationError("SBU code is required")
        if not data.get('sbu_name'):
            raise BusinessValidationError("SBU name is required")
        if not data.get('sbu_type'):
            raise BusinessValidationError("SBU type is required")
        if not data.get('manager'):
            raise BusinessValidationError("Manager is required")

        # Optional: Additional validations
        if data.get('sbu_code') and len(data['sbu_code']) < 3:
            raise BusinessValidationError("SBU code must be at least 3 characters")

    def validate_update(self, data):
        """SBU update validation"""
        # Check if updating with empty values
        if 'sbu_code' in data and not data['sbu_code']:
            raise BusinessValidationError("SBU code cannot be empty")
        if 'sbu_name' in data and not data['sbu_name']:
            raise BusinessValidationError("SBU name cannot be empty")