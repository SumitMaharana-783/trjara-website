from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .forms import ContactForm, DeliveryPartnerForm, ShopOwnerForm, AppUserForm
from .utils import (
    send_contact_email,
    send_delivery_partner_email,
    send_shop_owner_email,
    send_app_user_email,
)

@csrf_exempt
def submit_contact_form(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        form = ContactForm(data)
        if form.is_valid():
            form.save()
            send_contact_email(data)
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors})
    return JsonResponse({'error': 'Invalid request method'}, status=400)


@csrf_exempt
def submit_delivery_partner_form(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        form = DeliveryPartnerForm(data)
        if form.is_valid():
            form.save()
            send_delivery_partner_email(data)
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors})
    return JsonResponse({'error': 'Invalid request method'}, status=400)


@csrf_exempt
def submit_shop_owner(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        form = ShopOwnerForm(data)
        if form.is_valid():
            form.save()
            send_shop_owner_email(data)
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=400)


@csrf_exempt
def submit_app_user(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        form = AppUserForm(data)
        if form.is_valid():
            form.save()
            send_app_user_email(data)
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors})
    return JsonResponse({'success': False, 'error': 'Invalid request'})


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import render
from .forms import SellersSurveyForm

@require_POST
def submit_survey(request):
    form = SellersSurveyForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)




from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import render
from .forms import BuyerSurveyForm

@require_POST
@csrf_exempt  # Or keep your existing CSRF logic
def buyers_survey_view(request):
    post_data = request.POST.copy()

    # Join multiple values for checkboxes into a comma-separated string
    influence_values = request.POST.getlist('buyer_influence_factors')
    buyer_local_shopping_challenges = request.POST.getlist('buyer_local_shopping_challenges')
    buyer_online_attraction = request.POST.getlist('buyer_online_attraction')
    buyer_expected_digital_features  = request.POST.getlist('buyer_expected_digital_features ')
    post_data['buyer_influence_factors'] = ','.join(influence_values)
    post_data['buyer_local_shopping_challenges'] = ','.join(buyer_local_shopping_challenges)
    post_data['buyer_online_attraction'] = ','.join(buyer_online_attraction)
    post_data['buyer_expected_digital_features '] = ','.join(buyer_expected_digital_features )
    

    

    form = BuyerSurveyForm(post_data)
    if form.is_valid():
        form.save()
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)
