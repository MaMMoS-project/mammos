// The ipywidgets html-manager asks require.js for third-party widget modules
// before falling back to the CDN; point it at the local copies.
// _static/anywidget/index.js is the installed anywidget's bundle, copied
// by copy_anywidget in conf.py.
require.config({
    paths: {
        anywidget: document.documentElement.dataset.content_root + "_static/anywidget/index",
    },
});
