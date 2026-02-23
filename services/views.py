from django.shortcuts import render
from django.http import Http404  # Correct way to raise 404 in Django

# تعریف خدمات به صورت ثابت
SERVICES_DATA = [
    {
        'title': 'مشاوره پیش از جراحی',
        'description': 'ارزیابی تخصصی وضعیت فیزیکی و آزمایش های لازم قبل از عمل جراحی.',
        'slug': 'pre-surgery',
        'icon': '✚'
    },
    {
        'title': 'مشاوره اختلالات خواب',
        'description': 'تشخیص و درمان بی‌خوابی، آپنه خواب و خستگی‌های مزمن روزانه.',
        'slug': 'sleep-disorders',
        'icon': '🌙'
    },
    {
        'title' : 'عنوان آزمایشی ',
        'description': 'توضیح آزمایشی',
        'slug' : 'test'
    },


    # می‌توانید هر تعداد خدمت دیگر که خواستید اینجا اضافه کنید
]


def service_list(request):
    return render(request, 'services/service_list.html', {'services': SERVICES_DATA})


def service_detail(request, slug):
    # پیدا کردن خدمت مورد نظر بر اساس اسلاگ در لیست ثابت
    service = next((item for item in SERVICES_DATA if item['slug'] == slug), None)

    if service:
        return render(request, 'services/service_detail.html', {'service': service})
    else:
        raise Http404("Service not found")  # Django way to raise 404