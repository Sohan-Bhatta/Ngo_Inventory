from django.shortcuts import render

# Create your views here.

def home_page(request):
    return render(request, 'core/home.html')


def donor_page(request):
    return render(request, 'core/donor.html')


def voluntree_page(request):
    return render(request, 'core/voluntree.html')



def index_page(request):
    return render(request, 'core/index.html')
