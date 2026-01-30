from django.http import HttpResponse


# Create your views here.
def homepage(request):
    """
    Function responds to website root HTTP requests

    Returns index.html template - no db data returned

    Args:
        request (_type_): _description_

    Returns:
        _type_: _description_
    """
    return HttpResponse("Hello world")
