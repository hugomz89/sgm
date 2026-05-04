from django.shortcuts import render

def generic_filtered_list(request, model, filter_class, template):
    filtro = filter_class(request.GET, queryset=model.objects.all())
    return render(request, template, {
        'filter': filtro,
        'objects': filtro.qs
    })
