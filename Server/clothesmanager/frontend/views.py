from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.http import JsonResponse, FileResponse
from .printer import print_usage
from . import models
from . import pdf
from collections import defaultdict
import io

# Create your views here.
def index(request):
    items = models.Item.objects.all().order_by('category', 'name')
    category_lists = defaultdict(list)
    for item in items:
        if item.category == None:
            category_name = None
        else:
            category_name = item.category.name
        category_lists[category_name].append(item)
    print(dict(category_lists))
    return render(request, "frontend/index.html", {"title": "Clothes Manager", "category_lists": dict(category_lists)})

@csrf_exempt
@require_POST
def report_wear(request):
    item_id = request.POST.get("id", None)
    item = models.Item.objects.get(pk=item_id)
    w = models.Wear(item=item)
    w.save()
    return JsonResponse({
        "status": "success"
    })

@csrf_exempt
@require_POST
def print_item(request):
    item_id = request.POST.get("id", None)
    item = models.Item.objects.get(pk=item_id)
    wears = list(item.wear_set.all())
    print(item)
    print(wears)
    print_usage(item, wears)
    return JsonResponse({
        "status": "success"
    })

def barcodes(request):
    items = models.Item.objects.all()
    barcodes = []
    for item in items:
        barcodes.append({
            "name": item.name,
            "id": str(item.pk)
        })
    pdf_content = pdf.compile(barcodes)
    f = io.BytesIO(pdf_content)
    return FileResponse(f, content_type='application/pdf')
