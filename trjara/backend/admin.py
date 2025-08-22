from django.contrib import admin
from .models import ContactMessage, DeliveryPartner, ShopOwner, AppUser, Sellers_Survey, BuyersSurvey

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone', 'message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

@admin.register(DeliveryPartner)
class DeliveryPartnerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'email', 'city', 'vehicle', 'has_license', 'submitted_at')
    list_filter = ('gender', 'has_license', 'vehicle', 'city')
    search_fields = ('name', 'phone', 'email', 'city', 'pincode')
    readonly_fields = ('submitted_at',)
    ordering = ('-submitted_at',)

@admin.register(ShopOwner)
class ShopOwnerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'shop_name', 'city', 'shop_category', 'id_proof', 'shop_docs', 'created_at')
    list_filter = ('shop_category', 'id_proof', 'shop_docs', 'city')
    search_fields = ('name', 'phone', 'email', 'shop_name', 'city', 'pincode')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

@admin.register(AppUser)
class AppUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'gender')
    list_filter = ('gender',)
    search_fields = ('name', 'email', 'phone', 'id')



@admin.register(Sellers_Survey)
class SellersSurveyAdmin(admin.ModelAdmin):
    list_display = (
        "name", 
        "business_name", 
        "phone", 
        "city", 
        "state", 
        "category", 
        "has_website", 
        "willing_to_sell_on_platform", 
        "profit_margin"
    )
    list_filter = (
        "state", 
        "category", 
        "has_website", 
        "sales_affected_by_ecommerce",
        "affected_by_deep_discounting",
        "willing_to_sell_on_platform",
        "registered_marketplaces"
    )
    search_fields = ("name", "business_name", "city", "phone")
    ordering = ("state", "category", "name")
    list_per_page = 25

    fieldsets = (
        ("Basic Info", {
            "fields": ("name", "business_name", "phone", "city", "state", "category")
        }),
        ("Online Presence", {
            "fields": (
                "has_website",
                "registered_marketplaces",
                "willing_to_sell_on_platform",
                "willing_to_offer_promotions",
                "advertises_store",
                "uses_inventory_software"
            )
        }),
        ("E-commerce Impact", {
            "fields": (
                "sales_affected_by_ecommerce",
                "affected_by_deep_discounting",
                "noticed_loyalty_change",
                "store_projection"
            )
        }),
        ("Business Performance", {
            "fields": (
                "years_in_business",
                "repeat_customers_percentage",
                "customer_relationship_rating",
                "profit_margin"
            )
        }),
        ("Operations", {
            "fields": (
                "payment_methods",
                "stock_update_frequency",
                "competitive_advantage",
                "unique_products"
            )
        }),
        ("GST & Compliance", {
            "fields": ("has_gst", "charging_gst")
        }),
        ("Customer Retention", {
            "fields": ("discounts_to_retain",)
        }),
    )


@admin.register(BuyersSurvey)
class BuyersSurveyAdmin(admin.ModelAdmin):
    list_display = (
        'buyer_name',
        'buyer_phone',
        'buyer_city',
        'buyer_state',
        'buyer_shopping_preference',
        'buyer_online_replacement',
        'buyer_support_local_importance',
    )
    
    list_filter = (
        'buyer_state',
        'buyer_shopping_preference',
        'buyer_online_replacement',
        'buyer_support_local_importance',
    )

    search_fields = (
        'buyer_name',
        'buyer_phone',
        'buyer_city',
    )

    ordering = ('buyer_name',)

    fieldsets = (
        ('Personal Info', {
            'fields': ('buyer_name', 'buyer_phone', 'buyer_city', 'buyer_state')
        }),
        ('Shopping Preferences', {
            'fields': (
                'buyer_shopping_preference',
                'buyer_influence_factors',
                'buyer_local_shopping_challenges'
            )
        }),
        ('Local Store Experience', {
            'fields': (
                'buyer_local_store_expectations',
                'buyer_store_relationship_importance',
            )
        }),
        ('Online Platform Experience', {
            'fields': (
                'buyer_online_attraction',
                'buyer_online_replacement',
                'buyer_local_vs_online_competition',
            )
        }),
        ('Local Business Impact', {
            'fields': (
                'buyer_local_store_suffering',
                'buyer_support_local_importance',
                'buyer_digital_platform_inclination',
                'buyer_expected_digital_features',
            )
        }),
        ('Trust & Service', {
            'fields': (
                'buyer_trust_in_quality',
                'buyer_after_sales_experience',
                'buyer_local_payment_preference',
            )
        }),
    )
