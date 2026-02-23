from abc import ABC, abstractmethod

class BaseServiceHandler(ABC):
    form_class = None
    template_name = None

    def handle(self, request, service):
        if not self.form_class or not self.template_name:
            raise NotImplementedError

        if request.method == 'POST':
            form = self.form_class(request.POST)
            if form.is_valid():
                obj = form.save(commit=False)
                obj.service = service
                obj.save()
        else:
            form = self.form_class()

        return {
            'form': form,
            'service': service
        }