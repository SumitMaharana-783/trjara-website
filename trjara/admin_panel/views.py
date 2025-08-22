from django.contrib.auth import logout
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator
from backend.models import AppUser
from backend.models import ContactMessage, AppUser, ShopOwner, DeliveryPartner
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, redirect


def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)


@superuser_required
def admin_dashboard(request):
    return render(request, 'admin_panel/admin_dashboard.html')


def admin_login(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('admin_panel/admin_dashboard')
    return render(request, 'admin_panel/login.html')


# views.py in your 'accounts' or 'admin_panel' app


@csrf_exempt
def admin_login_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        remember_me = data.get('remember_me')

        user = authenticate(username=username, password=password)
        if user is not None and user.is_superuser:
            login(request, user)

            # If not remember me, expire session on browser close
            if not remember_me:
                request.session.set_expiry(86400)  # 24 hours in seconds
            else:
                request.session.set_expiry(1209600)  # 2 weeks

            return JsonResponse({'success': True, 'redirect_url': '/admin/admin_dashboard/'})
        else:
            return JsonResponse({'success': False, 'message': 'Invalid credentials or not authorized'}, status=401)

    return JsonResponse({'error': 'Invalid request'}, status=400)


def admin_logout(request):
    logout(request)
    return redirect('login')  # redirects to login page


@csrf_exempt
@login_required
def update_profile(request):
    if request.method == "POST" and request.user.is_superuser:
        data = json.loads(request.body)
        user = request.user
        user.first_name = data.get('first_name', '')
        user.last_name = data.get('last_name', '')
        user.email = data.get('email', '')
        user.save()
        return JsonResponse({"success": True})
    return JsonResponse({"error": "Unauthorized"}, status=403)


@csrf_exempt
@login_required
def change_password(request):
    if request.method == "POST" and request.user.is_superuser:
        data = json.loads(request.body)
        new_pass = data.get("new_password")
        confirm_pass = data.get("confirm_password")
        if new_pass != confirm_pass:
            return JsonResponse({"success": False, "error": "Passwords do not match"}, status=400)
        request.user.set_password(new_pass)
        request.user.save()
        return JsonResponse({"success": True})
    return JsonResponse({"error": "Unauthorized"}, status=403)


@login_required
def get_dashboard_counts(request):
    data = {
        "total_inquiries": ContactMessage.objects.count(),
        "total_users": AppUser.objects.count(),
        "total_shops": ShopOwner.objects.count(),
        "total_delivery": DeliveryPartner.objects.count(),
    }
    return JsonResponse(data)



from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Count
from datetime import timedelta
from backend.models import Sellers_Survey

def survey_graph_data(request):
    today = timezone.now().date()
    last_15_days = [today - timedelta(days=i) for i in range(14, -1, -1)]
    
    data = (
        Sellers_Survey.objects
        .filter(created_date__in=last_15_days)
        .values('created_date')
        .annotate(count=Count('id'))
    )

    date_count_map = {item['created_date']: item['count'] for item in data}
    
    graph_data = {
        "dates": [day.strftime("%Y-%m-%d") for day in last_15_days],
        "counts": [date_count_map.get(day, 0) for day in last_15_days]
    }

    return JsonResponse(graph_data)

from backend.models import BuyersSurvey

def buyers_graph_data(request):
    today = timezone.now().date()
    last_15_days = [today - timedelta(days=i) for i in range(14, -1, -1)]

    data = (
        BuyersSurvey.objects
        .filter(created_date__in=last_15_days)
        .values('created_date')
        .annotate(count=Count('id'))
    )

    date_count_map = {item['created_date']: item['count'] for item in data}

    graph_data = {
        "dates": [day.strftime("%Y-%m-%d") for day in last_15_days],
        "counts": [date_count_map.get(day, 0) for day in last_15_days]
    }

    return JsonResponse(graph_data)



@require_http_methods(["GET"])
def users_list(request):
    user_id = request.GET.get('id')
    if user_id:
        try:
            user = AppUser.objects.get(pk=user_id)
            return JsonResponse({
                'id': user.id,
                'name': user.name,
                'email': user.email,
                'phone': user.phone,
                'gender': user.gender
            })
        except AppUser.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

    gender = request.GET.get('gender', '')
    page = int(request.GET.get('page', 1))

    users = AppUser.objects.all()
    if gender:
        users = users.filter(gender=gender)

    paginator = Paginator(users, 5)
    page_obj = paginator.get_page(page)

    data = [{
        'id': u.id,
        'name': u.name,
        'email': u.email,
        'phone': u.phone,
        'gender': u.gender
    } for u in page_obj]

    return JsonResponse({
        'users': data,
        'total_pages': paginator.num_pages,
        'page': page_obj.number,
    })


@csrf_exempt
@require_http_methods(["POST"])
def update_user(request):
    if request.POST.get("id"):
        try:
            user = AppUser.objects.get(pk=request.POST['id'])
        except AppUser.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'User not found'})

        user.name = request.POST['name']
        user.email = request.POST['email']
        user.phone = request.POST['phone']
        user.gender = request.POST['gender']
        user.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'})


@csrf_exempt
@require_http_methods(["POST"])
def delete_user(request):
    try:
        data = json.loads(request.body)
        user = AppUser.objects.get(pk=data.get("id"))
        user.delete()
        return JsonResponse({'success': True})
    except AppUser.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'User not found'})

import csv
from django.http import HttpResponse
from django.views.decorators.http import require_GET


@require_GET
def download_users_csv(request):
    gender = request.GET.get('gender', '')

    users = AppUser.objects.all()
    if gender:
        users = users.filter(gender=gender)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="app_users.csv"'

    writer = csv.writer(response)
    writer.writerow(['Name', 'Email', 'Phone', 'Gender'])

    for user in users:
        writer.writerow([user.name, user.email, user.phone, user.gender])

    return response

from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods
from backend.models import ShopOwner
import json
import csv
from django.http import HttpResponse
from django.utils.text import capfirst


def format_category(category):
    return category.replace('_', ' ').title() if category else ""

@require_http_methods(["GET"])
def shop_users_filtered(request):
    page = int(request.GET.get('page', 1))
    category = request.GET.get("category", "")
    shop_docs = request.GET.get("shop_docs", "")
    id_proof = request.GET.get("id_proof", "")

    users = ShopOwner.objects.all().order_by("-created_at")

    if category:
        users = users.filter(shop_category=category)

    if shop_docs == "yes":
        users = users.exclude(shop_docs__isnull=True).exclude(shop_docs__exact='')
    elif shop_docs == "no":
        users = users.filter(shop_docs__isnull=True) | users.filter(shop_docs='')

    if id_proof == "yes":
        users = users.exclude(id_proof__isnull=True).exclude(id_proof__exact='')
    elif id_proof == "no":
        users = users.filter(id_proof__isnull=True) | users.filter(id_proof='')

    paginator = Paginator(users, 5)
    page_obj = paginator.get_page(page)

    data = [{
        'id': u.id,
        'name': u.name,
        'email': u.email,
        'phone': u.phone,
        'shop_name': u.shop_name,
        'shop_category': format_category(u.shop_category),
    } for u in page_obj]

    return JsonResponse({
        'users': data,
        'total_pages': paginator.num_pages,
        'page': page_obj.number,
    })

@require_http_methods(["GET"])
def get_shop_user(request):
    user_id = request.GET.get('id')
    try:
        user = ShopOwner.objects.get(pk=user_id)
        return JsonResponse({
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'phone': user.phone,
            'shop_name': user.shop_name,
            'shop_category': format_category(user.shop_category),
            'address': user.address,
            'city': user.city,
            'pincode': user.pincode,
            'id_proof': user.id_proof,
            'shop_docs': user.shop_docs,
            'created_at': user.created_at.strftime('%Y-%m-%d %H:%M:%S')
        })
    except ShopOwner.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

@csrf_exempt
@require_http_methods(["POST"])
def delete_shop_user(request):
    try:
        data = json.loads(request.body)
        user = ShopOwner.objects.get(pk=data.get("id"))
        user.delete()
        return JsonResponse({'success': True})
    except ShopOwner.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'User not found'})

@require_http_methods(["GET"])
def download_shop_users_csv(request):
    category = request.GET.get("category", "")
    shop_docs = request.GET.get("shop_docs", "")
    id_proof = request.GET.get("id_proof", "")

    users = ShopOwner.objects.all().order_by("-created_at")

    if category:
        users = users.filter(shop_category=category)

    if shop_docs == "yes":
        users = users.exclude(shop_docs__isnull=True).exclude(shop_docs__exact='')
    elif shop_docs == "no":
        users = users.filter(shop_docs__isnull=True) | users.filter(shop_docs='')

    if id_proof == "yes":
        users = users.exclude(id_proof__isnull=True).exclude(id_proof__exact='')
    elif id_proof == "no":
        users = users.filter(id_proof__isnull=True) | users.filter(id_proof='')

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="shop_users.csv"'

    writer = csv.writer(response)
    writer.writerow([
        "Name", "Email", "Phone", "Shop Name", "Category",
        "Address", "City", "Pincode", "ID Proof", "Shop Docs", "Created At"
    ])

    def format_value(value):
        return capfirst(value.replace("_", " ")) if value else ""

    for user in users:
        writer.writerow([
            user.name,
            user.email,
            user.phone,
            user.shop_name,
            format_value(user.shop_category),
            user.address,
            user.city,
            user.pincode,
            "Yes" if user.id_proof else "No",
            "Yes" if user.shop_docs else "No",
            user.created_at.strftime("%Y-%m-%d %H:%M:%S")
        ])

    return response


from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from backend.models import DeliveryPartner
import json
import csv

def format_vehicle_name(name):
    return name.replace('_', ' ').title()

def delivery_partners_list(request):
    page = int(request.GET.get('page', 1))
    page_size = 5
    gender_filter = request.GET.get('gender')
    vehicle_filter = request.GET.get('vehicle')
    license_filter = request.GET.get('has_license')  # NEW

    queryset = DeliveryPartner.objects.all().order_by('-submitted_at')
    if gender_filter:
        queryset = queryset.filter(gender=gender_filter)
    if vehicle_filter:
        queryset = queryset.filter(vehicle=vehicle_filter)
    if license_filter:
        queryset = queryset.filter(has_license=license_filter)  # NEW

    total_pages = (queryset.count() + page_size - 1) // page_size
    start = (page - 1) * page_size
    end = start + page_size

    data = [
        {
            'id': dp.id,
            'name': dp.name,
            'phone': dp.phone,
            'email': dp.email,
            'gender': dp.gender,
            'vehicle': format_vehicle_name(dp.vehicle)
        }
        for dp in queryset[start:end]
    ]
    return JsonResponse({'partners': data, 'page': page, 'total_pages': total_pages})


def delivery_partner_details(request):
    id = request.GET.get('id')
    try:
        dp = DeliveryPartner.objects.get(id=id)
        return JsonResponse({
            'name': dp.name,
            'phone': dp.phone,
            'email': dp.email,
            'dob': dp.dob.strftime('%Y-%m-%d'),
            'gender': dp.gender,
            'address': dp.address,
            'city': dp.city,
            'pincode': dp.pincode,
            'has_license': dp.has_license,
            'vehicle': format_vehicle_name(dp.vehicle),
            'submitted_at': dp.submitted_at.strftime('%Y-%m-%d %H:%M')
        })
    except DeliveryPartner.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)


@csrf_exempt
def delete_delivery_partner(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        id = data.get('id')
        try:
            DeliveryPartner.objects.get(id=id).delete()
            return JsonResponse({'success': True})
        except DeliveryPartner.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Not found'})


def export_delivery_partners_csv(request):
    gender = request.GET.get('gender')
    vehicle = request.GET.get('vehicle')
    license_filter = request.GET.get('has_license')  # NEW

    queryset = DeliveryPartner.objects.all()
    if gender:
        queryset = queryset.filter(gender=gender)
    if vehicle:
        queryset = queryset.filter(vehicle=vehicle)
    if license_filter:
        queryset = queryset.filter(has_license=license_filter)  # NEW

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="delivery_partners.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Name', 'Phone', 'Email', 'DOB', 'Gender', 'Address', 
        'City', 'Pincode', 'Has License', 'Vehicle', 'Submitted At'
    ])

    for dp in queryset:
        writer.writerow([
            dp.name, dp.phone, dp.email, dp.dob, dp.gender,
            dp.address, dp.city, dp.pincode, dp.has_license,
            format_vehicle_name(dp.vehicle), dp.submitted_at
        ])

    return response



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from backend.models import ContactMessage
import json
from django.core.paginator import Paginator
from django.utils.dateformat import format as django_date_format

def contact_messages_list(request):
    page = int(request.GET.get('page', 1))
    messages = ContactMessage.objects.order_by('-created_at')
    paginator = Paginator(messages, 5)
    page_obj = paginator.get_page(page)

    data = [{
        'id': msg.id,
        'name': msg.name,
        'email': msg.email,
        'phone': msg.phone,
    } for msg in page_obj.object_list]

    return JsonResponse({
        'messages': data,
        'page': page,
        'total_pages': paginator.num_pages
   })

def contact_message_detail(request):
    message_id = request.GET.get('id')
    try:
        msg = ContactMessage.objects.get(id=message_id)
        return JsonResponse({
            'id': msg.id,
            'name': msg.name,
            'email': msg.email,
            'phone': msg.phone,
            'message': msg.message,
            'created_at': django_date_format(msg.created_at, 'Y-m-d H:i:s')
        })
    except ContactMessage.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)

@csrf_exempt
def delete_contact_message(request):
    try:
        data = json.loads(request.body)
        msg_id = data.get('id')
        ContactMessage.objects.get(id=msg_id).delete()
        return JsonResponse({'success': True})
    except Exception:
        return JsonResponse({'success': False}, status=400)


import csv
from django.http import JsonResponse, HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
from backend.models import Sellers_Survey

def seller_survey_list(request):
    if request.method == "GET":
        page_number = request.GET.get("page", 1)
        surveys = Sellers_Survey.objects.all().order_by("-id")

        paginator = Paginator(surveys, 5)
        page = paginator.get_page(page_number)

        data = [
            {
                "id": s.id,
                "name": s.name,
                "business_name": s.business_name,
                "phone": s.phone,
                "state": s.state,
                "category": s.category,
            }
            for s in page
        ]

        return JsonResponse({
            "surveys": data,
            "total_pages": paginator.num_pages,
            "current_page": page.number,
        })

def seller_survey_detail(request, pk):
    if request.method == "GET":
        s = get_object_or_404(Sellers_Survey, pk=pk)
        data = {
            "Name": s.name,
            "Business Name": s.business_name,
            "Phone": s.phone,
            "City": s.city,
            "State": s.state,
            "Category": s.category,
            "Has Website": s.has_website,
            "Sales Affected by Ecommerce": s.sales_affected_by_ecommerce,
            "Affected by Discounts": s.affected_by_deep_discounting,
            "Years in Business": s.years_in_business,
            "Repeat Customers %": s.repeat_customers_percentage,
            "Willing to Sell Online": s.willing_to_sell_on_platform,
            "Offers Promotions": s.willing_to_offer_promotions,
            "Advertises Store": s.advertises_store,
            "Uses Inventory Software": s.uses_inventory_software,
            "Customer Relationship": s.customer_relationship_rating,
            "Loyalty Changed": s.noticed_loyalty_change,
            "Payment Methods": s.payment_methods,
            "Stock Update Frequency": s.stock_update_frequency,
            "Competitive Advantage": s.competitive_advantage,
            "Unique Products": s.unique_products,
            "On Marketplace": s.registered_marketplaces,
            "Discounts to Retain": s.discounts_to_retain,
            "Store Projection": s.store_projection,
            "Profit Margin": str(s.profit_margin),
            "Has GST": s.has_gst,
            "Charging GST": s.charging_gst,
        }
        return JsonResponse(data)

def seller_survey_delete(request, pk):
    if request.method == "DELETE":
        survey = get_object_or_404(Sellers_Survey, pk=pk)
        survey.delete()
        return JsonResponse({"success": True})
    return HttpResponseBadRequest("Invalid request")

def seller_survey_download_csv(request):
    surveys = Sellers_Survey.objects.all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="sellers_survey.csv"'

    writer = csv.writer(response)
    writer.writerow([
        "Name", "Business Name", "Phone", "City", "State", "Category",
        "Has Website", "Sales Affected by Ecommerce", "Affected by Discounts",
        "Years in Business", "Repeat Customers %", "Willing to Sell Online",
        "Offers Promotions", "Advertises Store", "Uses Inventory Software",
        "Customer Relationship", "Loyalty Changed", "Payment Methods",
        "Stock Update Frequency", "Competitive Advantage", "Unique Products",
        "On Marketplace", "Discounts to Retain", "Store Projection",
        "Profit Margin", "Has GST", "Charging GST"
    ])

    for s in surveys:
        writer.writerow([
            s.name, s.business_name, s.phone, s.city, s.state, s.category,
            s.has_website, s.sales_affected_by_ecommerce, s.affected_by_deep_discounting,
            s.years_in_business, s.repeat_customers_percentage, s.willing_to_sell_on_platform,
            s.willing_to_offer_promotions, s.advertises_store, s.uses_inventory_software,
            s.customer_relationship_rating, s.noticed_loyalty_change, s.payment_methods,
            s.stock_update_frequency, s.competitive_advantage, s.unique_products,
            s.registered_marketplaces, s.discounts_to_retain, s.store_projection,
            s.profit_margin, s.has_gst, s.charging_gst
        ])
    return response


from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.core.paginator import Paginator
from backend.models import BuyersSurvey

def buyers_survey_list(request):
    page = request.GET.get("page", 1)
    surveys = BuyersSurvey.objects.all().order_by("-id")
    paginator = Paginator(surveys, 10)  # 10 per page
    try:
        page_obj = paginator.page(page)
    except:
        page_obj = paginator.page(1)

    data = []
    for s in page_obj.object_list:
        data.append({
            "id": s.id,
            "buyer_name": s.buyer_name,
            "buyer_phone": s.buyer_phone,
            "buyer_state": s.buyer_state,
            "buyer_city": s.buyer_city,
            "buyer_shopping_preference": s.buyer_shopping_preference,
            "buyer_influence_factors": s.buyer_influence_factors,
        })

    return JsonResponse({
        "surveys": data,
        "num_pages": paginator.num_pages,
        "current_page": page_obj.number,
    })


def buyers_survey_detail(request, pk):
    s = get_object_or_404(BuyersSurvey, pk=pk)
    data = {
        "Buyer Name": s.buyer_name,
        "Phone": s.buyer_phone,
        "City": s.buyer_city,
        "State": s.buyer_state,
        "Shopping Preference": s.buyer_shopping_preference,
        "Influence Factors": s.buyer_influence_factors,
        "Local Shopping Challenges": s.buyer_local_shopping_challenges,
        "Local Store Expectations": s.buyer_local_store_expectations,
        "Store Relationship Importance": s.buyer_store_relationship_importance,
        "Online Attraction": s.buyer_online_attraction,
        "Online Replacement": s.buyer_online_replacement,
        "Local vs Online Competition": s.buyer_local_vs_online_competition,
        "Local Store Suffering": s.buyer_local_store_suffering,
        "Support Local Importance": s.buyer_support_local_importance,
        "Digital Platform Inclination": s.buyer_digital_platform_inclination,
        "Expected Digital Features": s.buyer_expected_digital_features,
        "Trust in Quality": s.buyer_trust_in_quality,
        "After Sales Experience": s.buyer_after_sales_experience,
        "Local Payment Preference": s.buyer_local_payment_preference,
        # "Investment Interest": s.buyer_investment_interest,
    }
    return JsonResponse(data)


def buyers_survey_delete(request, pk):
    if request.method == "DELETE":
        s = get_object_or_404(BuyersSurvey, pk=pk)
        s.delete()
        return JsonResponse({"success": True})
    return HttpResponseBadRequest("Invalid request")


import csv
from django.http import HttpResponse
from backend.models import BuyersSurvey

def download_buyers_survey_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="buyers_survey.csv"'

    writer = csv.writer(response)
    writer.writerow([
        "Buyer Name", "Phone", "State", "City",
        "Shopping Preference", "Influence Factors",
        "Local Shopping Challenges", "Local Store Expectations", "Store Relationship Importance",
        "Online Attraction", "Online Replacement", "Local vs Online Competition",
        "Local Store Suffering", "Support Local Importance", "Digital Platform Inclination",
        "Expected Digital Features", "Trust in Quality", "After Sales Experience",
        "Local Payment Preference"
    ])

    for s in BuyersSurvey.objects.all().order_by("-id"):
        writer.writerow([
            s.buyer_name,
            s.buyer_phone,
            s.buyer_state,
            s.buyer_city,
            s.buyer_shopping_preference,
            s.buyer_influence_factors,
            s.buyer_local_shopping_challenges,
            s.buyer_local_store_expectations,
            s.buyer_store_relationship_importance,
            s.buyer_online_attraction,
            s.buyer_online_replacement,
            s.buyer_local_vs_online_competition,
            s.buyer_local_store_suffering,
            s.buyer_support_local_importance,
            s.buyer_digital_platform_inclination,
            s.buyer_expected_digital_features,
            s.buyer_trust_in_quality,
            s.buyer_after_sales_experience,
            s.buyer_local_payment_preference,
        ])
    
    return response
