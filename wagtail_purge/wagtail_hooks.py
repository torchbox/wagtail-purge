from django.urls import include, path, reverse
from wagtail import hooks
from wagtail.admin.menu import AdminOnlyMenuItem

from . import admin_urls


@hooks.register("register_admin_urls")
def register_admin_urls():
    return [
        path(r"purge/", include(admin_urls)),
    ]


@hooks.register("register_settings_menu_item")
def register_purge_menu_item():
    return AdminOnlyMenuItem(
        "CDN purge",
        reverse("purge"),
        order=1000,
        icon_name="collapse-down",
    )
