# Snakey Maze browser build

Host the contents of `build/web/` together over HTTPS. Open `index.html`,
click the page to start, and steer with the arrow keys. The default template
uses `web.tar.gz` on ordinary static hosts and `web.apk` on itch.zone.

The pygbag 0.9.3 default template references these external URLs.

- `https://pygame-web.github.io/cdn/0.9.3/pythons.js` starts the Python 3.12 WebAssembly runtime.
- `https://pygame-web.github.io/cdn/0.9.3//browserfs.min.js` is a legacy script reference emitted by the template. The upstream 0.9.3 directory does not list this file. The game archives are extracted by Python.
- `https://pygame-web.github.io/cdn/0.9.3/empty.html` is the template's iframe source.

The loader fetches additional dependencies, including `/cdn/vtx.js` and
`/cdn/0.9.3/cpython312/main.js`, `main.wasm`, and `main.data` from
`https://pygame-web.github.io`. The service-worker URL in the HTML is
commented out. See the [upstream runtime directory](https://github.com/pygame-web/cdn/tree/main/0.9.3).

A scratch build with `--cdn ./runtime/` successfully rewrote the loader URL.
The option leaves runtime files to be supplied separately. An offline host
would need the runtime and its dependencies with their relative paths intact.
Browser execution and offline playback were unverified.
