#!/usr/bin/env python3
"""Build the InTown blog from content/blog/*.md.

  python3 scripts/build_blog.py            build into this repo
  python3 scripts/build_blog.py --root DIR build another checkout (used by the PR check)

Posts with `managed: true` get their HTML generated. Older hand-written posts are
left alone until they are refreshed, but still appear in the index and sitemap.
"""
import argparse, datetime, html, json, re
from pathlib import Path
import markdown

SITE = "https://intownsocial.com"
APP_STORE = "https://apps.apple.com/us/app/intown-social/id6756504466"
GOOGLE_PLAY = ""  # paste the Google Play URL here and every managed post gets the button
SHARE_IMAGE = f"{SITE}/assets/blog-share.png"
ORG = {"@type": "Organization", "name": "InTown", "url": f"{SITE}/",
       "logo": f"{SITE}/assets/blog-share.png",
       "sameAs": [APP_STORE, "https://www.instagram.com/intown_social/", "https://x.com/intownsocial"]}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
esc = lambda s: html.escape(str(s), quote=True)


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: missing front matter")
    meta = {}
    for line in m[1].splitlines():
        if not line.strip():
            continue
        key, sep, val = line.partition(":")
        if not sep:
            raise ValueError(f"{path.name}: bad front matter line: {line}")
        val = val.strip()
        if val[:1] == '"':
            val = json.loads(val)
        meta[key.strip()] = val
    for key in ("title", "date", "slug", "excerpt", "tag"):
        if not meta.get(key):
            raise ValueError(f"{path.name}: front matter needs '{key}'")
    if not SLUG.match(meta["slug"]) or meta["slug"] in ("index",) or path.stem != meta["slug"]:
        raise ValueError(f"{path.name}: slug must be lowercase-with-hyphens and match the filename")
    for key in ("date", "updated"):
        if meta.get(key):
            datetime.date.fromisoformat(meta[key])
    meta["managed"] = meta.get("managed") == "true"
    meta["agent"] = meta.get("agent") == "true"
    meta["body"] = m[2].strip()
    return meta


def load(root):
    posts = [parse(p) for p in sorted((root / "content/blog").glob("*.md"))]
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)


def nice(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d:%B} {d.day}, {d.year}"


def ld(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2).replace("<", "\\u003c")


def render(post, posts):
    url = f"{SITE}/blog/{post['slug']}.html"
    updated = post.get("updated") or post["date"]
    # Raw HTML is escaped, so a post can only ever contain formatted text.
    body = markdown.markdown(html.escape(post["body"], quote=False).replace("&gt; ", "> "),
                             extensions=["tables", "sane_lists"])
    body = re.sub(r'<a href="(https?://(?!intownsocial\.com)[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    related = [p for p in posts if p["slug"] != post["slug"]]
    related.sort(key=lambda p: p["tag"] != post["tag"])
    related_html = "\n".join(f'        <li><a href="{esc(p["slug"])}.html">{esc(p["title"])}</a></li>' for p in related[:3])
    data = ld({"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#post", "mainEntityOfPage": url, "headline": post["title"],
         "description": post["excerpt"], "datePublished": post["date"], "dateModified": updated,
         "image": SHARE_IMAGE, "author": ORG, "publisher": ORG, "articleSection": post["tag"], "inLanguage": "en"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": post["title"], "item": url}]}]})
    play = f'\n      <a href="{esc(GOOGLE_PLAY)}" target="_blank" rel="noopener">Get it on Google Play</a>' if GOOGLE_PLAY else ""
    changed = f'\n      <span class="post-date">Updated {nice(updated)}</span>' if updated != post["date"] else ""
    values = {
        "SEO_TITLE": esc(post.get("seo_title") or post["title"]), "TITLE": esc(post["title"]),
        "EXCERPT": esc(post["excerpt"]), "URL": url, "DATE": post["date"], "UPDATED": updated,
        "NICE_DATE": nice(post["date"]), "CHANGED": changed, "TAG": esc(post["tag"]), "IMAGE": SHARE_IMAGE,
        "JSONLD": data, "BODY": body, "RELATED": related_html, "PLAY": play, "APP_STORE": APP_STORE,
        "CTA_TITLE": esc(post.get("cta_title") or "Some connections just need a nudge"),
        "CTA_TEXT": esc(post.get("cta_text") or "InTown lets you know when friends are nearby, so catching up can actually happen."),
        "YEAR": post["date"][:4],
    }
    template = (Path(__file__).parent / "blog_template.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: values[m[1]], template)


def index_cards(posts):
    return "\n\n".join(f'''    <a href="{esc(p["slug"])}.html" class="blog-card">
      <div>
        <div class="bc-meta">
          <span class="bc-date">{nice(p["date"])}</span>
          <span class="bc-tag">{esc(p["tag"])}</span>
        </div>
        <h2 class="bc-title">{esc(p["title"])}</h2>
        <p class="bc-excerpt">{esc(p["excerpt"])}</p>
      </div>
      <span class="bc-arrow">→</span>
    </a>''' for p in posts)


def sitemap(posts):
    newest = max(p.get("updated") or p["date"] for p in posts)
    rows = [f"  <url>\n    <loc>{SITE}/</loc>\n  </url>",
            f"  <url>\n    <loc>{SITE}/blog/</loc>\n    <lastmod>{newest}</lastmod>\n  </url>"]
    rows += [f"  <url>\n    <loc>{SITE}/blog/{p['slug']}.html</loc>\n    <lastmod>{p.get('updated') or p['date']}</lastmod>\n  </url>" for p in posts]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def outputs(root):
    """Return {relative path: content} for every generated file."""
    posts = load(root)
    out = {f"blog/{p['slug']}.html": render(p, posts) for p in posts if p["managed"]}
    index = (root / "blog/index.html").read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- POSTS:START -->\n).*?(\n    <!-- POSTS:END -->)",
                     lambda m: m[1] + index_cards(posts) + m[2], index, flags=re.S)
    if n != 1:
        raise ValueError("blog/index.html: POSTS markers missing")
    out["blog/index.html"] = new
    out["sitemap.xml"] = sitemap(posts)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    root = ap.parse_args().root
    for rel, text in outputs(root).items():
        (root / rel).write_text(text, encoding="utf-8")
        print("built", rel)
