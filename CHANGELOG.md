# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

- Tests
- GitHub Action workflows, including PyPI Trusted publishing

### Removed

- Deprecated `{% include "wagtailadmin/pages/_editor_js.html" %}` from the
  admin template; this partial is scheduled for removal in Wagtail 8.0 and
  the package has no editor JS to inject

### Changed

- Support only Wagtail 7.4 - 8.1, Django 5.2 - 6.1, Python 3.12 - 3.15. Support for deprecated versions was removed
- Migrated `AdminOnlyMenuItem` from legacy `classname="icon icon-collapse-down"` to `icon_name="collapse-down"`
- Switched to `pyproject.toml` for metadata (PEP 621)

## 0.4.0

### Added

- Support Wagtail 5.2+, Django 5.0

## 0.3.0

### Added

- Support for Wagtail >= 4.1 (including 5.0), Django 4.1 and 4.2

### Removed

- Support for Django < 3.2, Wagtail < 4.1

## 0.2.0

### Added

 - Add support for Wagtail 3.0 and drop support for all Wagtail versions
   before 2.15

 - Drop support for all Django versions before 3.0
