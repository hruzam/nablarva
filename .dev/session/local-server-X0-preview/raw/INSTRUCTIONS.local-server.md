---
kind: instructions — how to build a capable local preview server; the seed of a new line, not its RUNBOOK
line: local-server (X0 · preview) — new 2026-12-11; no ledger yet, no head yet
by: lead.seswin (session-window's X2 head), on Majkee's word 2026-12-11: "create simple instruction file to new line like
  local-server-X0 to its raw how to build capable local server (php first, but not insisting on that only)"
status: UNCANONICAL seed — the line's head frames it (RUNBOOK, STATUS); Majkee releases
---

# A capable local preview server — PHP first

**Goal.** One command on this host that serves a chosen folder at `http://127.0.0.1:<port>` so local work can be looked
at in a browser before anything is published: PHP pages run, static files are served, and **claude.ai artifact pages**
(written as fragments — no `<!doctype>`, `<html>`, `<head>`, `<body>`) render as the claude.ai viewer renders them.

**Why now.** The session-window line's explainer page (`.dev/session/session-window-X3-bound-seat/raw/EXPLAINER.helper-window.html`)
previews locally only in part: a fragment opens, but its Mermaid diagram stays raw text, because the claude.ai viewer
wraps the fragment and injects Mermaid itself.

**What this host has** (home, read 2026-12-11): PHP 8.5.10 (built-in server `php -S`), Python 3.14.7 (`http.server`),
Node 26.8.1 with npx 11.16.0. No Caddy. Read versions again on the day you build.

## Step 1 — the one-liners (no code; usable today)

- PHP: `php -S 127.0.0.1:8080 -t <folder>` — runs `.php`, serves everything else; Ctrl-C stops it.
- Python, static only: `python3 -m http.server 8080 --bind 127.0.0.1 --directory <folder>`.
- A framework's own server where a project has one (for example `php artisan serve` in a Laravel project) — use it as
  the project says; the rules below still hold.

## Step 2 — the capable part: a PHP router (`php -S … router.php`)

The built-in server can hand every request to a router script. The router does four things:
1. keeps every request inside the served folder (resolve the real path; anything outside → 404);
2. a `.html` file that is a **fragment** (no `<!doctype` at the top and no `<html>`) → wrapped the way the claude.ai
   viewer wraps it: doctype, UTF-8, a viewport with `viewport-fit=cover`, then the fragment, then Mermaid from the CDN
   with `startOnLoad`; an optional `?theme=dark|light` sets `data-theme` on the root, to test both themes;
3. a full HTML page, a `.php` file or any other file → `return false`, so the built-in server serves or runs it as usual;
4. a folder with no index → a plain listing of its files (optional).

A sketch to start from — build it properly and test it before anyone relies on it:

```php
<?php // router.php — run: php -S 127.0.0.1:8080 -t <folder> router.php
$root = rtrim(realpath($_SERVER['DOCUMENT_ROOT']), '/') . '/';
$path = urldecode(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH));
$file = realpath($root . ltrim($path, '/'));
if ($file === false || strpos($file . (is_dir($file) ? '/' : ''), $root) !== 0) { http_response_code(404); exit('not found'); }
if (is_file($file) && preg_match('/\.html?$/i', $file)) {
    $html = file_get_contents($file);
    if (stripos(ltrim($html), '<!doctype') !== 0 && stripos($html, '<html') === false) {
        $theme = in_array($_GET['theme'] ?? '', ['dark', 'light'], true) ? $_GET['theme'] : '';
        header('Content-Type: text/html; charset=utf-8');
        echo '<!doctype html><html' . ($theme ? ' data-theme="' . $theme . '"' : '') . '><head><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>',
             $html,
             '<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js"></script>',
             '<script>mermaid.initialize({startOnLoad:true});</script></body></html>';
        return true;
    }
}
return false; // .php runs, static files and full pages are served by the built-in server
```

## Step 3 — one command for people and seats

A small launcher, for example `preview <folder> [port]`: picks a free port from 8080 up, starts `php -S` with the router
bound to `127.0.0.1`, prints the URL, stops on Ctrl-C. The code lives in nablarva `toolbox/<name>/` (a project tool,
after the naming law's sweep); a shell function that calls a **deployed copy** can follow through ia-sync later (like
`pane-view`'s `temple-pane-view.zsh`), by a reviewed merge, never by a path into a checkout.

## Step 4 — beyond PHP (when wanted)

- Live reload: a small polling snippet the router injects, or a tool such as browser-sync — only after its own check.
- Other stacks keep their own servers; the router is for plain pages and fragments.
- Caddy (if wanted for HTTPS or several sites): an ia-sync `install-pkgs` recipe first.

## Rules (from the start)

- **Bind `127.0.0.1` only.** Never `0.0.0.0` and never the tailnet unless Majkee releases that by name.
- **Serve a chosen folder, never a home folder or a repository root** — a root can hold `.env` files, keys or `.git`.
  Never serve `.majkee/` or `.hlm/`.
- Nothing runs in the background or at login without his word; Ctrl-C ends it.
- `npx <package>` downloads code at run time — only after its own release, with a pinned version.

## Checks before it is called done

The router wraps a fragment and leaves a full page untouched; `.php` runs; `../` and symlinks out of the folder give 404;
the server listens on loopback only (`ss -ltn`); the explainer page renders with its diagram in light and dark
(`?theme=dark`); a launcher refuses a busy port.

## Open — for the line's head and Majkee

- The tool's name (sweep it); previews only, or also his PHP projects' daily dev server; live reload or not.
- Not this line: `docs/ARCHITECTURE.md` · row "O2 — cross-host transport" mentions a "local-server" as a possible
  cross-host transport — a different question; keep the two apart unless Majkee joins them.
