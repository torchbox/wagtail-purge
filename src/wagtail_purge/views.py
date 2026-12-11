from typing import TYPE_CHECKING

from django import forms
from django.shortcuts import redirect, render
from django.utils.translation import gettext as _
from wagtail.admin import messages
from wagtail.admin.auth import user_passes_test
from wagtail.contrib.frontend_cache.utils import purge_url_from_cache


if TYPE_CHECKING:
    from django.http import HttpRequest, HttpResponse


class PurgePathForm(forms.Form):
    url = forms.URLField(
        required=True,
        label=_("URL"),
        help_text=_(
            "Enter the full URL to purge, including trailing slash, if needed."
        ),
    )


@user_passes_test(lambda u: u.is_superuser)
def purge(request: "HttpRequest") -> "HttpResponse":
    if request.method == "POST":
        form = PurgePathForm(request.POST)
        if form.is_valid():
            url = form.cleaned_data["url"]
            purge_url_from_cache(url)
            messages.success(request, _("Purge request submitted for %s") % url)
            return redirect("purge")
    else:
        form = PurgePathForm()

    return render(request, "index.html", {"form": form})
