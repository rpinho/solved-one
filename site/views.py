"""Small HTML components shared by the generated pages."""
from datetime import datetime, timezone
from html import escape
from urllib.parse import urlencode

from leaderboard import FAMILY_NAMES, HANDLE, REPO
from problem_records import SITE


def page(title, current, body, *, root="", description="", image="card.png"):
    nav = []
    for label, path in (("Leaderboard", "./"), ("Problems", "problems.html"),
                        ("Recent changes", "recent/"), ("Check it yourself", "verify/")):
        active = ' aria-current="page"' if current == label else ""
        nav.append(f'<a href="{root}{path}"{active}>{label}</a>')
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Solved One</title>
<meta property="og:title" content="{escape(title)} · Solved One">
<meta property="og:description" content="{escape(description or title)}">
<meta property="og:image" content="{SITE}{image}"><meta property="og:image:width" content="1200">
<meta property="og:image:height" content="{675 if image == "card.png" else 630}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}{image}">
<link rel="stylesheet" href="{root}style.css"></head>
<body><header><div class="wrap masthead"><a class="brand" href="{root}./">Solved One</a>
<nav aria-label="Main">{' '.join(nav)} <a href="{REPO}">GitHub ↗</a></nav></div></header>
<main class="wrap">{body}</main><footer><div class="wrap">
<p><a href="{REPO}#how-i-prevent-cheating">How I prevent cheating</a> · <a href="{REPO}/blob/main/CHANGELOG.md">Changelog</a></p>
<a href="{root}attribution.html">Licences and attribution</a></div></footer></body></html>"""


def columns(labels):
    return "<thead><tr>" + "".join(f'<th scope="col">{label}</th>' for label in labels) + "</tr></thead>"


def time_tag(day):
    return f'<time datetime="{day}">{day}</time>'


def stamp(timestamp):
    return datetime.fromtimestamp(timestamp, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def user_path(holder):
    return f"u/{holder[1:].lower()}/"


def user_link(holder, root=""):
    if HANDLE.fullmatch(holder):
        return f'<a href="{root}{user_path(holder)}">{escape(holder)}</a>'
    return escape(holder)


def filters(noun):
    buttons = "".join(f'<button type="button" data-filter="{v}" aria-pressed="{str(v == "all").lower()}">'
                      f'{v.title()}</button>' for v in ("all", *FAMILY_NAMES))
    return f"""<div id="filters" hidden><div class="buttons" role="group" aria-label="Filter by family">{buttons}</div>
<label class="search">Search {noun}<input id="search" type="search" placeholder="Name, holder or slug"></label></div>"""


def share_box(text, path):
    url = SITE + path
    intent = "https://x.com/intent/post?" + urlencode({"text": text, "url": url})
    return f"""<section class="share"><h2>Share this result</h2>
<p>{escape(text)} <a href="{url}">{url}</a></p>
<a class="action" href="{escape(intent)}">Post on X</a> <a class="quiet" href="card.png">Share image</a></section>"""


def chip(medal):
    reason = escape(f"{medal.tier.title()} · {medal.reason}")
    return f"""<span class="chip {medal.tier}" tabindex="0" title="{reason}">
<svg viewBox="0 0 24 24" width="21" height="21" role="img" aria-label="{reason}"><title>{reason}</title>
<path d="m6 12-2 9 5-2 3 4 2-10" fill="currentColor"/><circle cx="12" cy="9" r="7.5" fill="currentColor"/>
<circle cx="12" cy="9" r="4.5" fill="none" stroke="var(--panel)" stroke-width="1.4"/></svg>{medal.label}</span>"""
