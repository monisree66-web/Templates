import sys
from pathlib import Path
from django.conf import settings
from django.core.management import execute_from_command_line
from django.shortcuts import render
from django.urls import path

settings.configure(
    DEBUG=True, SECRET_KEY="practice-only", ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=["127.0.0.1", "localhost"],
    TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates",
                "DIRS": [Path(__file__).parent / "templates"]}],
)

def post_list(request):
    posts = [{"title": "My first post"}, {"title": "Django templates"}]
    return render(request, "blog/list.html", {"posts": posts})

urlpatterns = [path("", post_list)]

if __name__ == "__main__":
    execute_from_command_line(sys.argv)
