{% extends "!autosummary/module.rst" %}
{# Leave test suites out of the API reference. #}
{% set modules = modules | reject("equalto", "tests") | list %}
