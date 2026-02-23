from django.shortcuts import render, get_object_or_404
from .models import Service
from services.handlers.registry import SERVICE_HANDLERS

def service_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'services/service_list.html', {'services': services})


def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)

    handler = SERVICE_HANDLERS.get(service.slug)

    if handler:
        context = handler.handle(request, service)
        return render(request, handler.template_name, context)

    return render(
        request,
        'services/service_detail.html',
        {'service': service}
    )