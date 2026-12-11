from typing import TYPE_CHECKING

from django.urls import include, path, reverse
from django.utils.translation import gettext_lazy as _
from wagtail import hooks
from wagtail.admin.menu import AdminOnlyMenuItem

from . import admin_urls


if TYPE_CHECKING:
    from django.urls import URLPattern, URLResolver


@hooks.register("register_admin_urls")
def register_admin_urls() -> list["URLPattern | URLResolver"]:
    return [
        path(r"purge/", include(admin_urls)),
    ]


@hooks.register("register_settings_menu_item")
def register_purge_menu_item() -> AdminOnlyMenuItem:
    return AdminOnlyMenuItem(
        _("CDN purge"),
        reverse("purge"),
        order=1000,
        icon_name="collapse-down",
    )
