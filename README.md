# Wagtail Purge

A simple admin UI for removing individual pages from your CDN's cache. Assumes that your Wagtail site has already been configured with [frontend cache invalidation](https://docs.wagtail.org/en/stable/reference/contrib/frontendcache.html).

## Instructions

1. Install this app with `pip install wagtail-purge`
2. Add `"wagtail_purge"` to your `INSTALLED_APPS`
3. Visit 'CDN purge' in your admin settings menu

## Compatibility

- Wagtail 7.0 and above
- Django 4.2 and above
- Python 3.10 and above

![wagtail-purge screenshot](https://raw.githubusercontent.com/tomdyson/wagtail-purge/main/wagtail-purge.png)
