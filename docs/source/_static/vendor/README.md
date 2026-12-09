# Vendored third-party frontend assets for docs.

Each package is in a directory `<package>-<version>/` together with its
`LICENSE`. `conf.py` finds the files there and takes the versions from the
directory names, so they are not repeated elsewhere.

| Directory        | npm package                     | License      |
| ---------------- | ------------------------------- | ------------ |
| `popper-*`       | `@popperjs/core`                | MIT          |
| `tippy.js-*`     | `tippy.js`                      | MIT          |
| `requirejs-*`    | `requirejs`                     | MIT          |
| `html-manager-*` | `@jupyter-widgets/html-manager` | BSD-3-Clause |

Sources (replace `<version>`):
- https://unpkg.com/@popperjs/core@<version>/dist/umd/popper.min.js
- https://unpkg.com/@popperjs/core@<version>/LICENSE.md
- https://unpkg.com/tippy.js@<version>/dist/tippy-bundle.umd.min.js
- https://unpkg.com/tippy.js@<version>/dist/tippy.css
- https://unpkg.com/tippy.js@<version>/LICENSE
- https://requirejs.org/docs/release/<version>/minified/require.js
- https://cdn.jsdelivr.net/gh/requirejs/requirejs@<version>/LICENSE
- https://cdn.jsdelivr.net/npm/@jupyter-widgets/html-manager@<version>/dist/embed-amd.js
- https://cdn.jsdelivr.net/npm/@jupyter-widgets/html-manager@<version>/LICENSE

Updating:
- Replace the package's directory with one named after the new version,
  containing the downloaded files and `LICENSE`.
- For html-manager, use the version in myst-nb's default `nb_ipywidgets_js`;
  the docs build warns when the two differ.
- Check a page with widgets (e.g. the tommos-adapter meshes example) and one
  with entity tooltips (API reference) in a browser, with the developer
  console open.
