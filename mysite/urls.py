from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    # Everyone shares the demo account, so nobody can change its password and lock the others out.
    path("admin/password_change/", RedirectView.as_view(pattern_name="admin:index")),
    path("admin/", admin.site.urls),
    path("", include("blog.urls")),
]
