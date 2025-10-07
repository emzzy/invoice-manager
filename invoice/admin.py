from django.contrib import admin
from .models import Supplier, Invoice


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("reference", "name", "company_number")
    search_fields = ("reference", "name", "company_number")


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("number", "amount", "date_posted", "supplier")
    list_filter = ("supplier", "date_posted")
    search_fields = ("number",)
