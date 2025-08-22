# this is a migration script for excel to mysql on server 
# to run this migrations you need to store excel file (.xlsx) at the same location of this file.
# This script is only Buyer Suvery form


import os
import openpyxl
from django.core.management.base import BaseCommand
from backend.models import BuyersSurvey

class Command(BaseCommand):
    help = 'Import BuyersSurvey data from Excel'

    def handle(self, *args, **kwargs):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(BASE_DIR, 'import_data.xlsx')

        wb = openpyxl.load_workbook(file_path)
        ws = wb.active

        rows = list(ws.iter_rows(min_row=2, values_only=True))  # Skip header row

        created = 0
        skipped_rows = []

        def get_valid_choice(value, choices, default):
            if not value:
                return default
            val_str = str(value).strip()
            valid_values = {choice[0] for choice in choices}
            return val_str if val_str in valid_values else default

        for idx, row in enumerate(rows, start=2):  # start=2 to match Excel row numbers
            buyer_name = str(row[1]).strip() if row[1] else "Not Provided"
            buyer_phone = str(row[2]).strip() if row[2] else ""  # now allow empty
            buyer_city = str(row[3]).strip() if row[3] else "Not Provided"
            buyer_state = get_valid_choice(row[4], BuyersSurvey.STATE_CHOICES, "Not Provided")
            buyer_shopping_preference = get_valid_choice(row[5], BuyersSurvey.SHOPPING_PREF_CHOICES, "Offline")

            buyer_influence_factors = str(row[6]).strip() if row[6] else ""
            buyer_local_shopping_challenges = str(row[7]).strip() if row[7] else ""

            buyer_local_store_expectations = get_valid_choice(row[8], BuyersSurvey.EXPECTATION_CHOICES, "No")
            buyer_store_relationship_importance = get_valid_choice(row[9], BuyersSurvey.RELATIONSHIP_RATING_CHOICES, "1")

            buyer_online_attraction = str(row[10]).strip() if row[10] else ""
            buyer_online_replacement = get_valid_choice(row[11], BuyersSurvey.ONLINE_REPLACEMENT_CHOICES, "No")
            buyer_local_vs_online_competition = get_valid_choice(row[12], BuyersSurvey.ONLINE_COMPETE_CHOICES, "No")
            buyer_local_store_suffering = get_valid_choice(row[13], BuyersSurvey.LOCAL_IMPACT_CHOICES, "No")
            buyer_support_local_importance = get_valid_choice(row[14], BuyersSurvey.SUPPORT_LOCAL_CHOICES, "No")
            buyer_digital_platform_inclination = get_valid_choice(row[15], BuyersSurvey.DIGITAL_INCLINATION_CHOICES, "No")

            buyer_expected_digital_features = str(row[16]).strip() if row[16] else ""

            trust_raw = str(row[17]).strip() if row[17] else "Offline"
            buyer_trust_in_quality = trust_raw if trust_raw in {c[0] for c in BuyersSurvey.TRUST_CHOICES} else "Offline"

            buyer_after_sales_experience = get_valid_choice(row[18], BuyersSurvey.SERVICE_CHOICES, "Local stores")
            buyer_local_payment_preference = get_valid_choice(row[19], BuyersSurvey.PAYMENT_CHOICES, "Cash")

            try:
                BuyersSurvey.objects.create(
                    buyer_name=buyer_name,
                    buyer_phone=buyer_phone,
                    buyer_city=buyer_city,
                    buyer_state=buyer_state,
                    buyer_shopping_preference=buyer_shopping_preference,
                    buyer_influence_factors=buyer_influence_factors,
                    buyer_local_shopping_challenges=buyer_local_shopping_challenges,
                    buyer_local_store_expectations=buyer_local_store_expectations,
                    buyer_store_relationship_importance=buyer_store_relationship_importance,
                    buyer_online_attraction=buyer_online_attraction,
                    buyer_online_replacement=buyer_online_replacement,
                    buyer_local_vs_online_competition=buyer_local_vs_online_competition,
                    buyer_local_store_suffering=buyer_local_store_suffering,
                    buyer_support_local_importance=buyer_support_local_importance,
                    buyer_digital_platform_inclination=buyer_digital_platform_inclination,
                    buyer_expected_digital_features=buyer_expected_digital_features,
                    buyer_trust_in_quality=buyer_trust_in_quality,
                    buyer_after_sales_experience=buyer_after_sales_experience,
                    buyer_local_payment_preference=buyer_local_payment_preference,
                )
                created += 1
            except Exception as e:
                skipped_rows.append((idx, str(e)))

        self.stdout.write(self.style.SUCCESS(f"Import finished: {created} created, {len(skipped_rows)} skipped."))

        if skipped_rows:
            self.stdout.write(self.style.WARNING("Skipped rows detail:"))
            for row_num, reason in skipped_rows:
                self.stdout.write(f"Row {row_num}: {reason}")
