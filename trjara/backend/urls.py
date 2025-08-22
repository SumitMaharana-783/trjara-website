from django.urls import path
from .views import submit_contact_form
from .views import submit_delivery_partner_form, submit_shop_owner, submit_app_user, submit_survey, buyers_survey_view


urlpatterns = [
    path('submit-contact/', submit_contact_form, name='submit_contact'),
    path('submit-delivery-partner/', submit_delivery_partner_form, name='submit_delivery_partner'),
    path('submit-shop-owner/', submit_shop_owner, name='submit_shop_owner'),
    path('submit-app-user/', submit_app_user, name='submit_app_user'), 
    path('submit-survey/', submit_survey, name='submit_survey'),
    path('survey/', buyers_survey_view, name='buyers_survey'),
]