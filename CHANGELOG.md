# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

- Support for Wagtail 7.0–7.4 (including 7.0 LTS and 7.4 LTS)
- Support for Django 6.0
- Support for Python 3.13 and 3.14

### Removed

- Support for Wagtail 6.x (6.3 LTS reached end of life on 2026-05-01)
- Support for Django 5.0 (no supported Wagtail version pairs with it)
- Deprecated `{% include "wagtailadmin/pages/_editor_js.html" %}` from the
  admin template; this partial is scheduled for removal in Wagtail 8.0 and
  the package has no editor JS to inject

### Changed

- Minimum Wagtail bumped to 7.0
- Declared `python_requires = ">=3.10"`
- Migrated `AdminOnlyMenuItem` from legacy
  `classname="icon icon-collapse-down"` to `icon_name="collapse-down"`,
  matching Wagtail's documented MenuItem icon API
- Dropped obsolete `setup.cfg` (`bdist_wheel universal=1` is a Python 2/3
  legacy marker; `description-file` is superseded by
  `long_description_content_type` in `setup.py`)

## 0.4.0

### Changed

- Updated supported Wagtail versions to 5.2 and above
- Support for Django version 5.0

## 0.3.0

### Added

- Support for Wagtail versions >= 4.1 (including 5.0)
- Support for Django versions 4.1 and 4.2

### Removed

- Support for Django versions < 3.2
- Support for Wagtail versions < 4.1

## 0.2.0

### Added

 - Add support for Wagtail 3.0 and drop support for all Wagtail versions
   before 2.15
   
 - Drop support for all Django versions before 3.0
