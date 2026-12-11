# Wagtail Purge

[![License: MIT](https://img.shields.io/badge/MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![PyPI version](https://img.shields.io/pypi/v/wagtail-purge.svg?style=flat)](https://pypi.org/project/wagtail-purge)
[![Build status](https://img.shields.io/github/actions/workflow/status/torchbox/wagtail-purge/test.yml?branch=main)](https://github.com/torchbox/wagtail-purge/actions)


A simple admin UI for removing individual pages from your CDN's cache. Assumes that your Wagtail site has already been configured with [frontend cache invalidation](https://docs.wagtail.org/en/stable/reference/contrib/frontendcache.html).

## Instructions

1. Install this app with `pip install wagtail-purge`
2. Add `"wagtail_purge"` to your `INSTALLED_APPS`
3. Visit 'CDN purge' in your admin settings menu

## Compatibility

- Wagtail 7.4 and above
- Django 5.2 and above
- Python 3.12 and above

![wagtail-purge screenshot](https://raw.githubusercontent.com/tomdyson/wagtail-purge/main/wagtail-purge.png)
