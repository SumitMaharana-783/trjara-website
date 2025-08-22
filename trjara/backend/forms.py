from django import forms
from .models import ContactMessage, DeliveryPartner,  ShopOwner, AppUser

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']


class DeliveryPartnerForm(forms.ModelForm):
    class Meta:
        model = DeliveryPartner
        fields = ['name', 'phone', 'email', 'dob', 'gender', 'address', 'city', 'pincode', 'has_license', 'vehicle']


class ShopOwnerForm(forms.ModelForm):
    class Meta:
        model = ShopOwner
        fields = '__all__'


class AppUserForm(forms.ModelForm):
    class Meta:
        model = AppUser
        fields = '__all__'

from .models import Sellers_Survey

class SellersSurveyForm(forms.ModelForm):
    class Meta:
        model = Sellers_Survey
        fields = '__all__'

# from django import forms
from .models import BuyersSurvey


class BuyerSurveyForm(forms.ModelForm):
    class Meta:
        model= BuyersSurvey
        fields = '__all__'