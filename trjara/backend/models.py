from django.db import models

# Create your models here.

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"



class DeliveryPartner(models.Model):
    GENDER_CHOICES = [('male', 'Male'), ('female', 'Female'), ('other', 'Other')]
    LICENSE_CHOICES = [('yes', 'Yes'), ('no', 'No')]
    VEHICLE_CHOICES = [
        ('two_wheeler', 'Two-Wheeler'),
        ('four_wheeler', 'Four-Wheeler'),
        ('commercial', 'Commercial Vehicle'),
        ('no_vehicle', 'No Vehicle'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    email = models.EmailField()
    dob = models.DateField()
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES)
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    has_license = models.CharField(max_length=3, choices=LICENSE_CHOICES)
    vehicle = models.CharField(max_length=20, choices=VEHICLE_CHOICES)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"


class ShopOwner(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=10)
    email = models.EmailField()
    shop_name = models.CharField(max_length=255)
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    shop_category = models.CharField(max_length=50, choices=[
        ('franchise', 'Franchise'),
        ('local_store', 'Local Store'),
        ('brand', 'Brand')
    ])
    id_proof = models.CharField(max_length=3, choices=[('yes', 'Yes'), ('no', 'No')])
    shop_docs = models.CharField(max_length=3, choices=[('yes', 'Yes'), ('no', 'No')])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class AppUser(models.Model):
    USER_GENDER_CHOICES = [('male', 'Male'), ('female', 'Female'), ('other', 'Other')]
    
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, unique=True)
    gender = models.CharField(max_length=6, choices=USER_GENDER_CHOICES)

    def __str__(self):
        return self.name


from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Sellers_Survey(models.Model):
    STATE_CHOICES = [
        ('Andhra Pradesh', 'Andhra Pradesh'),
        ('Arunachal Pradesh', 'Arunachal Pradesh'),
        ('Assam', 'Assam'),
        ('Bihar', 'Bihar'),
        ('Chhattisgarh', 'Chhattisgarh'),
        ('Goa', 'Goa'),
        ('Gujarat', 'Gujarat'),
        ('Haryana', 'Haryana'),
        ('Himachal Pradesh', 'Himachal Pradesh'),
        ('Jharkhand', 'Jharkhand'),
        ('Karnataka', 'Karnataka'),
        ('Kerala', 'Kerala'),
        ('Madhya Pradesh', 'Madhya Pradesh'),
        ('Maharashtra', 'Maharashtra'),
        ('Manipur', 'Manipur'),
        ('Meghalaya', 'Meghalaya'),
        ('Mizoram', 'Mizoram'),
        ('Nagaland', 'Nagaland'),
        ('Odisha', 'Odisha'),
        ('Punjab', 'Punjab'),
        ('Rajasthan', 'Rajasthan'),
        ('Sikkim', 'Sikkim'),
        ('Tamil Nadu', 'Tamil Nadu'),
        ('Telangana', 'Telangana'),
        ('Tripura', 'Tripura'),
        ('Uttar Pradesh', 'Uttar Pradesh'),
        ('Uttarakhand', 'Uttarakhand'),
        ('West Bengal', 'West Bengal'),
        ('Andaman and Nicobar Islands', 'Andaman and Nicobar Islands'),
        ('Chandigarh', 'Chandigarh'),
        ('Dadra and Nagar Haveli and Daman and Diu', 'Dadra and Nagar Haveli and Daman and Diu'),
        ('Lakshadweep', 'Lakshadweep'),
        ('Delhi (National Capital Territory)', 'Delhi (National Capital Territory)'),
        ('Puducherry', 'Puducherry'),
        ('Jammu and Kashmir', 'Jammu and Kashmir'),
        ('Ladakh', 'Ladakh'),
    ]
    BUSINESS_CATEGORIES = [
        ("Groceries and General Stores", "Groceries and General Stores"),
        ("Fresh Produce (Fruits and Vegetables)", "Fresh Produce (Fruits and Vegetables)"),
        ("Meat, Poultry, and Fish", "Meat, Poultry, and Fish"),
        ("Dairy Products (Milk, Curd, Cheese, etc.)", "Dairy Products (Milk, Curd, Cheese, etc.)"),
        ("Bakery and Confectionery", "Bakery and Confectionery"),
        ("Beauty, Bangles and Personal Care Products", "Beauty, Bangles and Personal Care Products"),
        ("Clothing and Apparel (Men, Women, Kids)", "Clothing and Apparel (Men, Women, Kids)"),
        ("Footwear", "Footwear"),
        ("Jewelry and Accessories", "Jewelry and Accessories"),
        ("Home Furnishings and Decor", "Home Furnishings and Decor"),
        ("Kitchenware and Utensils", "Kitchenware and Utensils"),
        ("Furniture", "Furniture"),
        ("Electronics and Gadgets", "Electronics and Gadgets"),
        ("Books and Stationery", "Books and Stationery"),
        ("Hardware and Tools (plumbing, tiles, toilet seats, etc)", "Hardware and Tools (plumbing, tiles, toilet seats, etc)"),
        ("Medicines and Medical Supplies (Pharmacies)", "Medicines and Medical Supplies (Pharmacies)"),
        ("Florists (Flowers)", "Florists (Flowers)"),
        ("Toys and Baby Products", "Toys and Baby Products"),
        ("Sports Goods and Fitness Equipment", "Sports Goods and Fitness Equipment"),
        ("Handicrafts and Local Artisanal Products", "Handicrafts and Local Artisanal Products"),
        ("Mobile Phones and Accessories", "Mobile Phones and Accessories"),
        ("Optical Stores (Glasses and Sunglasses)", "Optical Stores (Glasses and Sunglasses)"),
        ("Pet Supplies", "Pet Supplies"),
        ("Restaurants and Eateries", "Restaurants and Eateries"),
        ("Sweet Shop", "Sweet Shop"),
        ("Tailors and Custom Clothing", "Tailors and Custom Clothing"),
        ("Event Management and Catering", "Event Management and Catering"),
        ("Hall and Venue Bookings", "Hall and Venue Bookings"),
        ("Coaching Centers and Classes", "Coaching Centers and Classes"),
        ("Paint and Construction Materials", "Paint and Construction Materials"),
        ("Gardening Supplies and Plants", "Gardening Supplies and Plants"),
        ("Gift Shops and Souvenirs", "Gift Shops and Souvenirs"),
        ("Music Instruments and Accessories", "Music Instruments and Accessories"),
        ("Antiques and Collectibles", "Antiques and Collectibles"),
        ("Photography and Printing Services", "Photography and Printing Services"),
        ("Bike and Car Rentals", "Bike and Car Rentals"),
        ("Religious Items and Supplies (Idols, Incense, etc.)", "Religious Items and Supplies (Idols, Incense, etc.)"),
        ("Laundry and Dry Cleaning", "Laundry and Dry Cleaning"),
        ("Hair and beauty salons", "Hair and beauty salons"),
        ("Watch and Accessories", "Watch and Accessories"),
        ("Tattoo and Piercing Parlors", "Tattoo and Piercing Parlors"),
        ("Fitness Studios (Yoga, Zumba, Gym)", "Fitness Studios (Yoga, Zumba, Gym)"),
        ("Security and Surveillance Systems and broadband services", "Security and Surveillance Systems and broadband services"),
        ("Packaging and Shipping Supplies", "Packaging and Shipping Supplies"),
        ("Automobile Spare Parts and Accessories", "Automobile Spare Parts and Accessories"),
        ("Mattresses and Bedding", "Mattresses and Bedding"),
        ("Curtains, Blinds,carpets and Rugs", "Curtains, Blinds,carpets and Rugs"),
        ("Party Supplies and Decorations", "Party Supplies and Decorations"),
        ("Wedding and Event Planning", "Wedding and Event Planning"),
        ("Pet Grooming and Veterinary Services", "Pet Grooming and Veterinary Services"),
        ("Aquarium and Fish Supplies", "Aquarium and Fish Supplies"),
        ("Fireworks and Festive Items", "Fireworks and Festive Items"),
        ("Solar Energy Products", "Solar Energy Products"),
        ("Water Purifiers and Filters", "Water Purifiers and Filters"),
        ("Medical Equipment", "Medical Equipment"),
        ("Bicycle Sales and Repairs", "Bicycle Sales and Repairs"),
        ("Car Wash and Detailing Services", "Car Wash and Detailing Services"),
        ("Doctor's checkup clinic", "Doctor's checkup clinic"),
        ("Other", "Other"),
    ]
    WEBSITE_CHOICES = [
        ("Yes", "Yes"),
        ("No", "No"),
    ]
    SALES_IMPACT_CHOICES = [
        ("Yes", "Yes"),
        ("No", "No"),
    ]
    DISCOUNT_IMPACT_CHOICES = [
        ("Yes", "Yes"),
        ("No", "No"),
    ]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    business_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20, unique=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, choices=STATE_CHOICES)
    category = models.CharField(max_length=100, choices=BUSINESS_CATEGORIES)
    has_website = models.CharField(
        max_length=3,
        choices=WEBSITE_CHOICES,
        verbose_name="Do you have your own website to sell online?")
    sales_affected_by_ecommerce = models.CharField(
        max_length=3,
        choices=SALES_IMPACT_CHOICES,
        verbose_name="Has your sales decreased because of e-commerce platforms like Flipkart and Blinkit?"
    )
    affected_by_deep_discounting = models.CharField(
        max_length=3,
        choices=DISCOUNT_IMPACT_CHOICES,
        verbose_name="Is your business affected by deep discounting given by online platforms?"
    )
    years_in_business = models.CharField(
        max_length=10,
        verbose_name="Since how many years are you running your business?"
    )

    repeat_customers_percentage = models.CharField(
        max_length=10,
        verbose_name="Repeat customers? (Percentage %)"
    )
    willing_to_sell_on_platform = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Are you willing to sell online on a platform which enables you to sell locally and also pan India under your shop name and also serve your regular customers with same day delivery?"
    )

    willing_to_offer_promotions = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Would you be willing to offer discounts or promotions through the platform?"
    )
    advertises_store = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Do you currently advertise your store and products?"
    )

    uses_inventory_software = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Are you currently using any software for inventory or sales management?"
    )

    customer_relationship_rating = models.PositiveSmallIntegerField(
        choices=[(i, str(i)) for i in range(1, 6)],
        verbose_name="Rate your relationship with existing customers"
    )

    noticed_loyalty_change = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Have you noticed any changes in customer loyalty due to the availability of online options?"
    )

    payment_methods = models.CharField(
        max_length=20,
        choices=[
            ("Cash", "Cash"),
            ("Cash / UPI", "Cash / UPI"),
            ("Debit / Credit card", "Debit / Credit card"),
            ("All", "All")
        ],
        verbose_name="You currently accept payments through?"
    )

    stock_update_frequency = models.CharField(
        max_length=10,
        choices=[
            ("1 month", "1 month"),
            ("2 months", "2 months"),
            ("3 months", "3 months"),
            ("4 months", "4 months"),
            ("6 months", "6 months"),
            ("12 months", "12 months"),
        ],
        verbose_name="How often do you update your stock per year?"
    )
    competitive_advantage = models.CharField(
        max_length=20,
        choices=[
            ("Low price", "Low price"),
            ("Special product", "Special product"),
            ("Quality", "Quality"),
            ("Goodwill", "Goodwill"),
            ("Experience", "Experience"),
        ],
        verbose_name="What do you think sets you apart from your competitors?"
    )

    unique_products = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Do you offer any unique products or services that are hard to find elsewhere?"
    )

    registered_marketplaces = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Are you currently registered on any online marketplaces?"
    )

    discounts_to_retain = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Do you often have to offer discounts or promotions to retain customers?"
    )

    store_projection = models.CharField(
        max_length=50,
        choices=[
            ("Sales will remain same or increase", "Sales will remain same or increase"),
            ("Will lead to closure of business", "Will lead to closure of business"),
        ],
        verbose_name="What is your projected condition of your store if you do not go online?"
    )
    profit_margin = models.DecimalField(
        max_digits=5,  # e.g. 100.00 max
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name="Profit margin (Percentage %)"
    )

    has_gst = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Do you have GST number?"
    )

    charging_gst = models.CharField(
        max_length=3,
        choices=[("Yes", "Yes"), ("No", "No")],
        verbose_name="Are you currently charging GST from your customers?"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    created_date = models.DateField(auto_now_add=True)
    

    def __str__(self):
        return self.name


from django.db import models

class BuyersSurvey(models.Model):
    STATE_CHOICES = [
        ('Andhra Pradesh', 'Andhra Pradesh'),
        ('Arunachal Pradesh', 'Arunachal Pradesh'),
        ('Assam', 'Assam'),
        ('Bihar', 'Bihar'),
        ('Chhattisgarh', 'Chhattisgarh'),
        ('Goa', 'Goa'),
        ('Gujarat', 'Gujarat'),
        ('Haryana', 'Haryana'),
        ('Himachal Pradesh', 'Himachal Pradesh'),
        ('Jharkhand', 'Jharkhand'),
        ('Karnataka', 'Karnataka'),
        ('Kerala', 'Kerala'),
        ('Madhya Pradesh', 'Madhya Pradesh'),
        ('Maharashtra', 'Maharashtra'),
        ('Manipur', 'Manipur'),
        ('Meghalaya', 'Meghalaya'),
        ('Mizoram', 'Mizoram'),
        ('Nagaland', 'Nagaland'),
        ('Odisha', 'Odisha'),
        ('Punjab', 'Punjab'),
        ('Rajasthan', 'Rajasthan'),
        ('Sikkim', 'Sikkim'),
        ('Tamil Nadu', 'Tamil Nadu'),
        ('Telangana', 'Telangana'),
        ('Tripura', 'Tripura'),
        ('Uttar Pradesh', 'Uttar Pradesh'),
        ('Uttarakhand', 'Uttarakhand'),
        ('West Bengal', 'West Bengal'),
        ('Andaman and Nicobar Islands', 'Andaman and Nicobar Islands'),
        ('Chandigarh', 'Chandigarh'),
        ('Dadra and Nagar Haveli and Daman and Diu', 'Dadra and Nagar Haveli and Daman and Diu'),
        ('Lakshadweep', 'Lakshadweep'),
        ('Delhi (National Capital Territory)', 'Delhi (National Capital Territory)'),
        ('Puducherry', 'Puducherry'),
        ('Jammu and Kashmir', 'Jammu and Kashmir'),
        ('Ladakh', 'Ladakh'),
    ]

    SHOPPING_PREF_CHOICES = [
        ('Online', 'Online'),
        ('Offline', 'Offline'),
    ]

    INFLUENCE_CHOICES = [
        ('Price', 'Price'),
        ('Convenience', 'Convenience'),
        ('Product variety', 'Product variety'),
        ('Delivery', 'Delivery'),
        ('Discount', 'Discount'),
        ('No human interaction', 'No human interaction'),
        ('Relationship', 'Relationship'),
    ]

    CHALLENGE_CHOICES = [
        ('High price', 'High price'),
        ('Less convenience', 'Less convenience'),
        ('Time taking', 'Time taking'),
        ('Less product variety', 'Less product variety'),
        ('No home delivery', 'No home delivery'),
        ('Less discount', 'Less discount'),
        ('Human interaction', 'Human interaction'),
        ('All of the above', 'All of the above'),
        ('Nothing', 'Nothing'),
    ]
    EXPECTATION_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
        ('Sometimes', 'Sometimes'),
    ]
    RELATIONSHIP_RATING_CHOICES = [(str(i), str(i)) for i in range(1, 6)]
    
    ONLINE_ATTRACTION_CHOICES = [
        ('Discount', 'Discount'),
        ('Fast delivery', 'Fast delivery'),
        ('Variety', 'Variety'),
        ('Convenience', 'Convenience'),
        ('All of the above', 'All of the above'),
    ]

    ONLINE_REPLACEMENT_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
        ('Partially', 'Partially'),
    ]

    ONLINE_COMPETE_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]
    LOCAL_IMPACT_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
        ('Not sure', 'Not sure'),
    ]

    SUPPORT_LOCAL_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]

    DIGITAL_INCLINATION_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]

    PLATFORM_FEATURE_CHOICES = [
        ('Product variety', 'Product variety'),
        ('Online payment', 'Online payment'),
        ('No human interaction', 'No human interaction'),
        ('Easy browsing', 'Easy browsing'),
        ('Fast delivery', 'Fast delivery'),
    ]
    TRUST_CHOICES = [
        ('Offline', 'Offline stores'),
        ('Online', 'Online stores'),
    ]

    SERVICE_CHOICES = [
        ('Local stores', 'Local stores'),
        ('Online stores', 'Online stores'),
    ]

    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('Cash/UPI', 'Cash/UPI'),
        ('Card', 'Card'),
        ('Pay later', 'Pay later'),
    ]
    INVESTOR_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]

    id = models.AutoField(primary_key=True)
    buyer_name = models.CharField(max_length=255)
    buyer_phone = models.CharField(max_length=20, unique=True)
    buyer_city = models.CharField(max_length=100)
    buyer_state = models.CharField(max_length=100, choices=STATE_CHOICES)

    # Shopping Preferences
    buyer_shopping_preference = models.CharField(max_length=20, choices=SHOPPING_PREF_CHOICES)
    buyer_influence_factors = models.TextField(blank=True)
    # buyer_local_shopping_challenges = models.CharField(max_length=50, choices=CHALLENGE_CHOICES)
    buyer_local_shopping_challenges = models.TextField(blank=True)
    
    
    # Local Store Experience
    buyer_local_store_expectations = models.CharField(
        max_length=20,
        choices=EXPECTATION_CHOICES,
        verbose_name="Are local stores meeting expectations?"
    )

    buyer_store_relationship_importance = models.CharField(
        max_length=1,
        choices=RELATIONSHIP_RATING_CHOICES,
        verbose_name="Importance of store-owner relationship (1–5)"
    )
    
    # Online Platform Experience
    # buyer_online_attraction = models.CharField(
    #     max_length=30,
    #     choices=ONLINE_ATTRACTION_CHOICES,
    #     verbose_name="Most attractive feature of online platforms"
    # )
    buyer_online_attraction = models.TextField(
    blank=True,
    verbose_name="Most attractive feature of online platforms"
)

    buyer_online_replacement = models.CharField(
        max_length=10,
        choices=ONLINE_REPLACEMENT_CHOICES,
        verbose_name="Online replaced local shopping?"
    )

    buyer_local_vs_online_competition = models.CharField(
        max_length=3,
        choices=ONLINE_COMPETE_CHOICES,
        verbose_name="Can local stores compete with online platforms?"
    )
    # Local Business Impact
    buyer_local_store_suffering = models.CharField(
        max_length=10,
        choices=LOCAL_IMPACT_CHOICES,
        verbose_name="Are local stores suffering due to e-commerce?"
    )

    buyer_support_local_importance = models.CharField(
        max_length=3,
        choices=SUPPORT_LOCAL_CHOICES,
        verbose_name="Is it important to support local businesses?"
    )

    buyer_digital_platform_inclination = models.CharField(
        max_length=3,
        choices=DIGITAL_INCLINATION_CHOICES,
        verbose_name="Would you shop more from local stores via digital platform?"
    )

    buyer_expected_digital_features = models.TextField(
    blank=True,
    verbose_name="Expected features in a digital local shopping platform"
)

     # Trust & Service
    buyer_trust_in_quality = models.CharField(
        max_length=10,
        choices=TRUST_CHOICES,
        verbose_name="Whom do you trust the most in terms of quality?"
    )

    buyer_after_sales_experience = models.CharField(
        max_length=20,
        choices=SERVICE_CHOICES,
        verbose_name="Where did you experience better after-sales service?"
    )

    buyer_local_payment_preference = models.CharField(
        max_length=15,
        choices=PAYMENT_CHOICES,
        verbose_name="Preferred payment method when shopping locally"
    )
    # buyer_investment_interest = models.CharField(
    #     max_length=3,
    #     choices=INVESTOR_CHOICES,
    #     verbose_name="Do you wish to support retailers and become our initial investor?"
    # )
    created_at = models.DateTimeField(auto_now_add=True)
    created_date = models.DateField(auto_now_add=True)
    


    def __str__(self):
        return self.buyer_name

