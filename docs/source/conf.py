# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
from __future__ import annotations

import importlib.metadata
import os
import re
from pathlib import Path
import shutil
import sys
from typing import TYPE_CHECKING

import anywidget
from sphinx.domains.python import PythonDomain
from sphinx.ext import intersphinx
from sphinx.util import logging

sys.path.insert(0, str(Path(__file__).parent.resolve()))
logger = logging.getLogger(__name__)


def vendored(package: str, file: str) -> str:
    """Return the path of a vendored file relative to _static/.

    Vendored files live in _static/vendor/<package>-<version>/.
    """
    static = Path(__file__).parent / "_static"
    matches = list(static.glob(f"vendor/{package}-*/{file}"))
    if len(matches) != 1:
        raise ValueError(f"Expected one vendored {package} {file}, found {matches}")
    return matches[0].relative_to(static).as_posix()


if TYPE_CHECKING:
    from sphinx import addnodes, application, environment
    from docutils.nodes import Element
    from sphinx.application import Sphinx
    from sphinx.builders import Builder
    from sphinx.config import Config
    from sphinx.environment import BuildEnvironment
# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "MaMMoS"
copyright = "2025, Thomas Schrefl, Swapneel Amit Pathak, Andrea Petrocchi, Samuel Holt, Martin Lang, Hans Fangohr"
author = "Thomas Schrefl, Swapneel Amit Pathak, Andrea Petrocchi, Samuel Holt, Martin Lang, Hans Fangohr"
# release = '0.1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

nitpicky = True
nitpick_ignore = [
    ('py:class', 'owlready2.entity.ThingClass'),
]

extensions = [
    "mammos_entity_role",
    "myst_nb",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

myst_enable_extensions = [
    "amsmath",
    "colon_fence",
    "dollarmath",
    "amsmath",
]
myst_heading_anchors = 3
# myst-nb shows the output mime type with the lowest number. Its defaults rank
# widgets first (10), then text/html (30), image/png (50), ..., text/latex (90)
# and text/plain (100). Widgets only work with saved widget state and many,
# e.g. mammos-entity's EntityCollection, need a live kernel, so 95 prefers
# every static representation and only beats text/plain. That is the case for
# pyvista's html backend, whose output has nothing else.
nb_mime_priority_overrides = [("html", "application/vnd.jupyter.widget-view+json", 95)]
# Widget views are rendered by the ipywidgets html-manager (embed-amd.js),
# which needs require.js. myst-nb loads both from CDNs by default; these are
# vendored copies (see _static/vendor/README.md). The html-manager asks
# require.js for third-party widget modules first and falls back to its
# default CDN (jsDelivr); requirejs-config.js maps anywidget to a local copy
# (see copy_anywidget).
nb_ipywidgets_js = {
    vendored("requirejs", "require.min.js"): {},
    "js/requirejs-config.js": {},
    vendored("html-manager", "embed-amd.js"): {},
}
templates_path = ["_templates"]
autosummary_generate = True
autosummary_generate_overwrite = True
autodoc_mock_imports = ["esys-escript"]
autodoc_class_signature = "separated"
autoclass_content = "class"
autodoc_typehints = "description"
autodoc_type_aliases = {
    # get correct forwarding for Quantity class; sphinx seems to only see `Quantity`,
    # not the full qualified name, for safety we anyway but both.
    "mammos_units.Quantity": "astropy.units.Quantity",
    "Quantity": "astropy.units.Quantity",
}
python_use_unqualified_type_names = True
autodoc_default_options = {
    # Autodoc members
    "members": True,
    # Autodoc undocumented memebers
    "undoc-members": True,
    # Autodoc private memebers
    "private-members": False,
    # Autodoc special members (for the moment only __init__)
    "special-members": "__init__",
    # Narrowed down by skip_foreign_imported_member.
    "imported-members": True,
}
intersphinx_mapping = {
    "astropy": ("https://docs.astropy.org/en/stable", None),
    "ontopy": ("https://emmo-repo.github.io/EMMOntoPy/latest/", None),
    "matplotlib": ("https://matplotlib.org/stable", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
    "owlready2": ("https://owlready2.readthedocs.io/en/latest/", None),
    "pandas": ("https://pandas.pydata.org/docs/", None),
    "pydantic": ("https://docs.pydantic.dev/latest", None),
    "python": ("https://docs.python.org/3", None),
    "pyvista": ("https://docs.pyvista.org/", None),
    "h5py": ("https://docs.h5py.org/en/stable/", None),
}
exclude_patterns = ["**.ipynb_checkpoints"]
numfig = True
numfig_format = {
    'figure': 'Figure %s',
    'table': 'Table %s',
    'code-block': 'Listing %s',
}
# export NB_EXECUTION_MODE=force on the command line to run notebooks
nb_execution_mode = os.environ.get("NB_EXECUTION_MODE", "off")
nb_execution_in_temp = True
nb_execution_timeout = -1

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_css_files = [vendored("tippy.js", "tippy.css"), "css/custom.css"]
# Popper and tippy are UMD bundles: once require.js is loaded they register via
# an anonymous define() instead of as globals, which require.js rejects
# ("Mismatched anonymous define()") and which breaks widgets and the entity
# tooltips. Priority 400 loads them before myst-nb's require.js (500).
html_js_files = [
    (vendored("popper", "popper.min.js"), {"priority": 400}),
    (vendored("tippy.js", "tippy-bundle.umd.min.js"), {"priority": 400}),
    "js/entity_tippy_click.js",
]
html_logo = "_static/logo.png"
html_favicon = "_static/favicon.png"
html_show_sourcelink = False
html_sourcelink_suffix = ''
html_theme_options = {
    "external_links": [
        {"name": "MaMMoS project", "url": "https://mammos-project.github.io"},
    ],
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/MaMMoS-project",
            "icon": "fab fa-github-square",
        },
    ],
    "header_links_before_dropdown": 6,
    "logo": {
        "text": "documentation",
    },
    "secondary_sidebar_items": ["page-toc", "notebook-badges"],
}
html_sidebars = {
    "changelog": [],
    "design": [],
}


# -- Code to fix various Sphinx issues related to type hints -----------------

TYPE_REFERENCE_REWRITES = {
    "mammos_units.Quantity": "astropy.units.Quantity",
    "mammos_units.UnitBase": "astropy.units.UnitBase",
    "mammos_units.Unit": "astropy.units.Unit",
}


def _rewrite_type_annotation(annotation: str | None) -> str | None:
    if annotation is None:
        return None
    for src, dst in TYPE_REFERENCE_REWRITES.items():
        annotation = annotation.replace(src, dst)
    return annotation


def autodoc_process_signature_handler(
    app: application.Sphinx,  # noqa: ARG001
    what: str,  # noqa: ARG001
    name: str,  # noqa: ARG001
    obj,  # noqa: ANN001,ARG001
    options,  # noqa: ANN001,ARG001
    signature: str | None,
    return_annotation: str | None,
):
    return (
        _rewrite_type_annotation(signature),
        _rewrite_type_annotation(return_annotation),
    )


# code snippet for fixing mapping for pathlib.Path, taken from
# https://github.com/tox-dev/pyproject-api/blob/136e5ded8f65fb157c2e5fee5e8e05de9eefcdd4/docs/conf.py
class PatchedPythonDomain(PythonDomain):
    def resolve_xref(  # noqa: PLR0913,PLR0917
        self,
        env: BuildEnvironment,
        fromdocname: str,
        builder: Builder,
        type: str,  # noqa: A002
        target: str,
        node: resolve_xref,
        contnode: Element,
    ) -> Element:
        # fixup some wrongly resolved mappings
        mapping = {
            "pathlib._local.Path": "pathlib.Path",
        }
        if target in mapping:
            target = node["reftarget"] = mapping[target]
        return super().resolve_xref(
            env, fromdocname, builder, type, target, node, contnode
        )


# A custom handler for :py:data:`numpy.typing.ArrayLike`
# Based on https://github.com/sphinx-doc/sphinx/issues/13308
def missing_reference_handler(
    app: application.Sphinx,
    env: environment.BuildEnvironment,
    node: addnodes.pending_xref,
    contnode,
):
    target = node["reftarget"]
    mapped_target = TYPE_REFERENCE_REWRITES.get(target)
    if mapped_target:
        node["reftarget"] = mapped_target
        return intersphinx.missing_reference(app, env, node, contnode)

    if "." in target and node["reftype"] == "class":
        # Try again as `obj` so we pick up Unions, TypeVars and other things
        if target.startswith("ophyd_async"):
            # Pick it up from our domain
            domain = env.domains[node["refdomain"]]
            refdoc = node.get("refdoc")
            return domain.resolve_xref(
                env, refdoc, app.builder, "data", target, node, contnode
            )
        else:
            # pass it to intersphinx with the right type
            node["reftype"] = "data"
            return intersphinx.missing_reference(app, env, node, contnode)


def skip_foreign_imported_member(
    app: application.Sphinx,
    what: str,
    name: str,
    obj,  # noqa: ANN001
    skip: bool,  # noqa: ARG001
    options,  # noqa: ANN001,ARG001
) -> bool | None:
    """Skip imported module members, except re-exports from the module's submodules.

    ``tommos_adapter.create_mesh``, defined in ``tommos_adapter._mesh``, is
    kept; ``pytest`` imported into a module is skipped. Names in the module's
    ``__all__`` are always kept.
    """
    if what != "module":
        return None
    # Set by autodoc while it collects the members of this module.
    module_name = app.env.current_document.autodoc_module
    obj_module = getattr(obj, "__module__", None)
    if not isinstance(obj_module, str) or obj_module == module_name:
        return None
    if name in getattr(sys.modules.get(module_name), "__all__", ()):
        return None
    if obj_module.startswith(module_name + "."):
        return None
    return True


def copy_anywidget(app: application.Sphinx, exception: Exception | None) -> None:
    """Copy the installed anywidget's AMD bundle and license to _static/anywidget/.

    The installed copy matches the widget state of notebooks executed during the
    build.
    """
    if exception is not None or app.builder.format != "html":
        return
    dist = importlib.metadata.distribution("anywidget")
    (license_file,) = (
        f for f in dist.files if f.match("*.dist-info/licenses/LICENSE")
    )
    bundle = Path(anywidget.__file__).with_name("nbextension") / "index.js"
    dest = Path(app.outdir, "_static", "anywidget")
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(bundle, dest / "index.js")
    shutil.copyfile(license_file.locate(), dest / "LICENSE")


def check_html_manager_version(
    app: application.Sphinx,  # noqa: ARG001
    config: Config,  # noqa: ARG001
) -> None:
    """Warn if myst-nb's default html-manager differs from the vendored one."""
    # Reads a default from myst-nb internals; anything unexpected only warns.
    try:
        from myst_nb.core.config import NbParserConfig

        field = NbParserConfig.__dataclass_fields__["ipywidgets_js"]
        (expected,) = {
            match[1]
            for url in field.default_factory()
            if (match := re.search(r"html-manager@([^/]+)/", url))
        }
    except Exception as e:  # noqa: BLE001
        logger.warning("Could not read myst-nb's html-manager version: %r", e)
        return
    html_manager_dir = Path(vendored("html-manager", "embed-amd.js")).parent
    version = html_manager_dir.name.removeprefix("html-manager-")
    if expected != version:
        logger.warning(
            "myst-nb uses @jupyter-widgets/html-manager %s, but %s is vendored; "
            "see _static/vendor/README.md",
            expected,
            version,
        )


def setup(app: application.Sphinx):
    app.connect("autodoc-process-signature", autodoc_process_signature_handler)
    app.connect("autodoc-skip-member", skip_foreign_imported_member)
    app.connect("config-inited", check_html_manager_version)
    app.connect("build-finished", copy_anywidget)
    app.connect("missing-reference", missing_reference_handler)
    app.add_domain(PatchedPythonDomain, override=True)
