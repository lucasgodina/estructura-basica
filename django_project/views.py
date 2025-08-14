from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>Hola Mundo!</h1>")


def about(request):
    return HttpResponse(
        """
                        <h2>Sobre mi<h2>
                        <h3>Lucas Godina</h3>
                        <p>Este es mi primer proyecto en Django.</p>
                        """
    )
