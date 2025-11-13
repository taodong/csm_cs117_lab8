from django.http import HttpResponse
from django.views.generic.base import TemplateView

# Create your views here.
def index(request):
    return HttpResponse("Hello world! This is notes index.")

class IndexPageView(TemplateView):
    template_name = "index.html"