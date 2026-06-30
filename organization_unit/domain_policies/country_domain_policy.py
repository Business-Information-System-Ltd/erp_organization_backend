from organization_unit.common.exceptions.exceptions import BusinessValidationError
import re

class CountryDomainPolicy:
    def validate_create(self, data):
        """
        Validate country creation data.
        """
        # Required fields
        if not data.get('country_code'):
            raise BusinessValidationError("Country code is required")
        if not data.get('country_name'):
            raise BusinessValidationError("Country name is required")
        
        # Validate country_code format (2-3 uppercase letters)
        country_code = data.get('country_code')
        if country_code:
            if not re.match(r'^[A-Z]{2,3}$', country_code):
                raise BusinessValidationError("Country code must be 2 or 3 uppercase letters")
        
        # Validate country_name length
        country_name = data.get('country_name')
        if country_name and len(country_name) < 2:
            raise BusinessValidationError("Country name must be at least 2 characters")
        if country_name and len(country_name) > 100:
            raise BusinessValidationError("Country name must not exceed 100 characters")
        
        # Validate country_short_code if provided
        short_code = data.get('country_short_code')
        if short_code:
            if not re.match(r'^[A-Z0-9]{2,3}$', short_code):
                raise BusinessValidationError("Country short code must be 2-3 characters")
    
    def validate_update(self, data):
        """
        Validate country update data.
        """
        if 'country_code' in data and not data['country_code']:
            raise BusinessValidationError("Country code cannot be empty")
        if 'country_name' in data and not data['country_name']:
            raise BusinessValidationError("Country name cannot be empty")
        
        # Validate country_code format if provided
        country_code = data.get('country_code')
        if country_code:
            if not re.match(r'^[A-Z]{2,3}$', country_code):
                raise BusinessValidationError("Country code must be 2 or 3 uppercase letters")
        
        # Validate country_short_code if provided
        short_code = data.get('country_short_code')
        if short_code:
            if not re.match(r'^[A-Z0-9]{2,3}$', short_code):
                raise BusinessValidationError("Country short code must be 2-3 characters")
                