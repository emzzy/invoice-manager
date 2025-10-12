import csv
from django.core.management.base import BaseCommand, CommandError
from invoice.models import Invoice, Supplier
from django.db import transaction
from datetime import datetime


class Command(BaseCommand):
    help = "Import invoices from a CSV file"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str)

    def handle(self, *args, **options):

        file_path = options["csv_file"]

        with open(file_path, newline="") as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # skip header row
            with transaction.atomic():
                for i, row in enumerate(reader, start=1):
                    self.import_row(row)

            self.stdout.write(self.style.SUCCESS("Invoices imported successfully."))
            self.stdout.write(self.style.SUCCESS(f"Total invoices: {Invoice.objects.count()}"))
            self.stdout.write(self.style.SUCCESS(f"Total suppliers: {Supplier.objects.count()}"))

    def import_row(self, row):

        supplier, _ = Supplier.objects.get_or_create(
            reference=row[3],
            defaults={
                "name": row[4],
                "company_number": row[5],
            },
        )
        
        Invoice.objects.update_or_create(
            number=row[0],
            #supplier=supplier,
            defaults={
                "amount": row[1],
                "date_posted": datetime.strptime(row[2], "%Y-%m-%d").date(),                
            },
        )
