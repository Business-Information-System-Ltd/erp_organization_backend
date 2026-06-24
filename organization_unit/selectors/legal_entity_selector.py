from django.db import connection


class LegalEntitySelector:

    def list_entities(self, filters):
        sql = """
        SELECT
            id,
            legal_entity_code,
            legal_entity_name,
            registration_number,
            tax_registration_number,
            country_code,
            presentation_currency,
            updated_at
        FROM org_legal_entity_profiles
        WHERE 1=1
        """

        params = []

        if filters.get("q"):
            sql += """
                AND (
                    legal_entity_code LIKE %s
                    OR legal_entity_name LIKE %s
                )
            """
            q = f"%{filters['q']}%"
            params.extend([q, q])

        if filters.get("legal_entity_code"):
            sql += " AND legal_entity_code LIKE %s"
            params.append(f"%{filters['legal_entity_code']}%")

        sql += " ORDER BY legal_entity_code"

        return self._fetch_all(sql, params)

    def get_entity(self, entity_id):
        sql = """
        SELECT * FROM org_legal_entity_profiles
        WHERE id = %s
        """
        return self._fetch_one(sql, [entity_id])

    def _fetch_all(self, sql, params):
        with connection.cursor() as cursor:
            cursor.execute(sql, params)
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def _fetch_one(self, sql, params):
        rows = self._fetch_all(sql, params)
        return rows[0] if rows else None