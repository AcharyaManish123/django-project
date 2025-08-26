from django.shortcuts import render
from django.http import HttpResponse , HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
# Create your views here.
monthly_challenge={
    "january":"HEy its jan",
    "feb":"HEy its feb",
    "mar":"hey its mar"
}
def index(request):
    months=list(monthly_challenge.keys())
    list_items=""
    for month in months:
        month_capitalized=month.capitalize()
        path_to=reverse("monthly_challenge",args=[month])
        list_items+=f'<li><a href="{path_to}">{month_capitalized}</a></li>'

    
    
    response_data= f"<ul>{list_items}</ul>"
    return HttpResponse(response_data)

def monthly_challenges(request, month):
    try:
        challenge_request=monthly_challenge[month]

    except:
        return HttpResponseNotFound("Not valid")    
    return HttpResponse(challenge_request)

def monthly_challenge_1(request, month):

    months=list(monthly_challenge.keys())
    if month>len(months):
        return HttpResponseNotFound("Invalid")  
    else:
        redirect_month=months[month-1]
        redirect_path=reverse("monthly_challenge",args=[redirect_month])
        return HttpResponseRedirect(redirect_path)

