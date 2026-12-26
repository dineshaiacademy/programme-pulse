"""A plain page for reading the stand-in tickets and documents. Run on port 8090."""

from html import escape

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from tools.workhub import library

app = FastAPI(title="Workhub viewer")

STYLE = """
body{margin:0;font:17px/1.6 system-ui,sans-serif;color:#0f172a;background:#f4f7fb}
header{background:#0a1628;color:#fff;padding:.8rem 2rem}header a{color:#fff;margin-right:1.5rem}
main{max-width:820px;margin:1.5rem auto;padding:1.5rem 2rem;
background:#fff;border:1px solid #d9e1ec}
.text{white-space:pre-wrap;font:inherit;margin:0}.muted{color:#56657a}
.comment{border-top:1px solid #d9e1ec;padding:.7rem 0}
"""


def layout(title: str, body: str) -> HTMLResponse:
    return HTMLResponse(
        f"<!doctype html><html lang='en'><meta charset='utf-8'><title>{escape(title)}</title>"
        f"<style>{STYLE}</style><header><a href='/'>Tickets and pages</a>"
        f"Local stand-in for Jira and Confluence. Sample data.</header><main>{body}</main></html>"
    )


@app.get("/")
def index() -> HTMLResponse:
    tickets = "".join(
        f"<li><a href='/tickets/{t['key']}'>{t['key']}</a> {escape(t['summary'])} "
        f"<span class='muted'>({t['status']})</span></li>"
        for t in library.tickets()
    )
    pages = "".join(
        f"<li><a href='/pages/{p['id']}'>{escape(p['title'])}</a></li>"
        for p in library.pages().values()
    )
    return layout("Workhub", f"<h1>Tickets</h1><ul>{tickets}</ul><h1>Pages</h1><ul>{pages}</ul>")


@app.get("/tickets/{key}")
def show_ticket(key: str) -> HTMLResponse:
    t = library.ticket(key)
    if t is None:
        raise HTTPException(404)
    comments = "".join(
        f"<div class='comment'><strong>{escape(c['author'])}</strong>"
        f"<p class='text'>{escape(c['body'])}</p></div>"
        for c in t["comments"]
    )
    return layout(
        t["key"],
        f"<p class='muted'>{t['key']} · {t['type']} · {t['status']} · {t['priority']} priority</p>"
        f"<h1>{escape(t['summary'])}</h1><p class='text'>{escape(t['description'])}</p>"
        f"<h2>Comments</h2>{comments or '<p>None yet.</p>'}",
    )


@app.get("/pages/{page_id}")
def show_page(page_id: str) -> HTMLResponse:
    page = library.pages().get(page_id)
    if page is None:
        raise HTTPException(404)
    return layout(page["title"], f"<pre class='text'>{escape(page['body'])}</pre>")
