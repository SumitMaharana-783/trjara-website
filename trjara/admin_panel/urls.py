
from django.urls import path
from .views import admin_dashboard, admin_login, admin_logout
from .views import admin_login_api
from .views import update_profile, change_password
from . import views

urlpatterns = [
    path('login/',admin_login, name='login'), 
    path('logout/', admin_logout, name='admin_logout'),
    path('admin_dashboard/', admin_dashboard, name='admin_dashboard'),
    path('admin-login/', admin_login_api, name='admin_login_api'),
    path('update-profile/', update_profile, name='update_profile'),
    path('change-password/', change_password, name='change_password'),
    path('dashboard-counts/', views.get_dashboard_counts, name='dashboard_counts'),
    path('survey-graph-data/', views.survey_graph_data, name='survey_graph_data'),
    path('buyers-graph-data/', views.buyers_graph_data, name='buyers_graph_data'),

    
    path('users/', views.users_list, name='users_list'),
    path('users/update/', views.update_user, name='update_user'),
    path('users/delete/', views.delete_user, name='delete_user'),
    path('users/download/', views.download_users_csv, name='download_users_csv'),
    
    path('shop-users/filtered/', views.shop_users_filtered),
    path('shop-users/details/', views.get_shop_user),
    path('shop-users/delete/', views.delete_shop_user),
    path("shop-users/download/", views.download_shop_users_csv, name="download_shop_users_csv"),
    
    path('delivery-partners/', views.delivery_partners_list, name='delivery_partners_list'),
    path('delivery-partners/details/', views.delivery_partner_details, name='delivery_partner_details'),
    path('delivery-partners/delete/', views.delete_delivery_partner, name='delete_delivery_partner'),
    path('delivery-partners/export-csv/', views.export_delivery_partners_csv, name='export_delivery_partners_csv'),
    
    path('contact-messages/', views.contact_messages_list, name='contact_messages_list'),
    path('contact-messages/details/', views.contact_message_detail, name='contact_message_detail'),
    path('contact-messages/delete/', views.delete_contact_message, name='delete_contact_message'),
    
    path("seller-survey/list/", views.seller_survey_list, name="seller_survey_list"),
    path("seller-survey/detail/<int:pk>/", views.seller_survey_detail, name="seller_survey_detail"),
    path("seller-survey/delete/<int:pk>/", views.seller_survey_delete, name="seller_survey_delete"),
    path("seller-survey/download/", views.seller_survey_download_csv, name="seller_survey_download_csv"),
    
    path("buyers-survey/list/", views.buyers_survey_list, name="buyers_survey_list"),
    path("buyers-survey/detail/<int:pk>/", views.buyers_survey_detail, name="buyers_survey_detail"),
    path("buyers-survey/delete/<int:pk>/", views.buyers_survey_delete, name="buyers_survey_delete"),
    path("buyers-survey/download-csv/", views.download_buyers_survey_csv, name="buyers_survey_download_csv"),

]