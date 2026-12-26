#!/usr/bin/env python3
"""Check a blog agent's change before it can go live.

  python3 scripts/check_blog_pr.py --base origin/DEFAULT_BRANCH --head HEAD
  python3 scripts/check_blog_pr.py --count      how many agent posts are live

Reads the head commit as data and never runs anything from it.
"""
import argparse, datetime, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import build_blog

ALLOWED = re.compile(r"(blog/[a-z0-9-]+\.html|content/blog/[a-z0-9-]+\.md|content/blog/_ops/BACKLOG\.md|sitemap\.xml)\Z")
MAX_PER_WEEK = 3
BANNED = [
    (r"\b10\s?k\+?|\b10,000\+?\s+(?:active\s+)?users", "user count is not approved"),
    (r"\b100\+\s+cities", "city count is not approved"),
    (r"4\.8\s?(?:★|stars?|out of|/\s?5)", "app rating is not approved"),
    (r"\b(?:intown|we|our)\b[^.\n]{0,120}\bhistory\b", "location-history claim about InTown is not confirmed"),
    (r"then discarded|\b(?:intown|we)\b[^.\n]{0,40}(?:n't|not|never|no)\b[^.\n]{0,20}\b(?:collect|store|sell|log)", "data-handling claim about InTown is not confirmed"),
    (r"(?:our|intown)\s+users\s+(?:say|report|tell)", "invented user feedback"),
    (r"[\u2013\u2014]", "en or em dash; use a comma, colon, semicolon or hyphen"),
    (r"<[a-zA-Z/!]", "raw HTML"),
    (r"\]\(\s*(?!https://|[a-z0-9-]+\.html|\./|#)", "link that is not https or another blog post"),
]


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def check(base, head):
    errors = []
    fork = git("merge-base", base, head).decode().strip()
    changes = [l.split("\t") for l in git("diff", "--name-status", "--no-renames", fork, head).decode().splitlines()]
    if not changes:
        return ["nothing changed"]
    for status, path in changes:
        if not ALLOWED.match(path):
            errors.append(f"{path}: outside the blog, agents may not touch it")
        elif status == "D":
            errors.append(f"{path}: agents may not delete files")
    for line in git("ls-tree", "-r", head, "--", "blog", "content/blog", "sitemap.xml").decode().splitlines():
        if line.split()[0] not in ("100644", "100755"):
            errors.append(f"{line.split(chr(9))[-1]}: symlinks and submodules are not allowed")
    if errors:
        return errors

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for path in git("ls-tree", "-r", "--name-only", head, "--", "blog", "content/blog", "sitemap.xml").decode().splitlines():
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_bytes(git("show", f"{head}:{path}"))
        try:
            built, posts = build_blog.outputs(root), build_blog.load(root)
        except Exception as e:
            return [f"build failed: {e}"]
        # Only the card list in the index may differ from the live page.
        strip = lambda s: re.sub(r"(<!-- POSTS:START -->).*?(<!-- POSTS:END -->)", r"\1\2", s, flags=re.S)
        if strip(git("show", f"{fork}:blog/index.html").decode()) != strip((root / "blog/index.html").read_text(encoding="utf-8")):
            errors.append("blog/index.html: only the post list may change")
        for path, text in built.items():
            if not (root / path).exists() or (root / path).read_text(encoding="utf-8") != text:
                errors.append(f"{path}: out of date, run scripts/build_blog.py")
        for _, path in changes:
            if path.startswith("blog/") and path not in built:
                errors.append(f"{path}: edit the .md source and set managed: true instead")

    by_path = {f"content/blog/{p['slug']}.md": p for p in posts}
    added = [by_path[p] for s, p in changes if s == "A" and p in by_path]
    if len(added) > 1:
        errors.append("only one new post per pull request")
    for post in added:
        if not post["agent"]:
            errors.append(f"{post['slug']}: new agent posts need agent: true")
        day = datetime.date.fromisoformat(post["date"])
        recent = [p for p in posts if p["agent"] and 0 <= (day - datetime.date.fromisoformat(p["date"])).days < 7]
        if len(recent) > MAX_PER_WEEK:
            errors.append(f"{post['slug']}: more than {MAX_PER_WEEK} new posts in 7 days")

    slugs = {p["slug"] for p in posts}
    for path in [p for _, p in changes if p in by_path]:
        post, name = by_path[path], path
        if not post["managed"]:
            errors.append(f"{name}: needs managed: true")
        text = "\n".join([post["title"], post["excerpt"], post.get("seo_title", ""), post.get("cta_title", ""), post.get("cta_text", ""), post["body"]])
        for pattern, why in BANNED:
            hit = re.search(pattern, text, re.I)
            if hit:
                errors.append(f"{name}: {why} (found {hit[0]!r})")
        if len(post.get("seo_title") or post["title"]) > 65:
            errors.append(f"{name}: search title is over 65 characters")
        if not 70 <= len(post["excerpt"]) <= 165:
            errors.append(f"{name}: excerpt should be 70 to 165 characters, is {len(post['excerpt'])}")
        if re.search(r"^# ", post["body"], re.M):
            errors.append(f"{name}: no H1 in the body, the title is the H1")
        if len(re.findall(r"^## ", post["body"], re.M)) < 3:
            errors.append(f"{name}: needs at least 3 sections")
        links = re.findall(r"\]\(\s*([^)\s]+)", post["body"])
        outside = {l for l in links if l.startswith("https://") and "intownsocial.com" not in l}
        if len(outside) < 3:
            errors.append(f"{name}: needs at least 3 linked outside sources, has {len(outside)}")
        inside = {l[:-5] for l in links if re.fullmatch(r"[a-z0-9-]+\.html", l)}
        if len(inside & slugs - {post["slug"]}) < 1:
            errors.append(f"{name}: needs a link to another InTown post")
        for missing in inside - slugs:
            errors.append(f"{name}: links to {missing}.html, which does not exist")
    return errors


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--base"); ap.add_argument("--head", default="HEAD"); ap.add_argument("--count", action="store_true")
    a = ap.parse_args()
    if a.count:
        print(sum(p["agent"] for p in build_blog.load(Path(__file__).resolve().parent.parent)))
        sys.exit()
    problems = check(a.base, a.head)
    print("\n".join(f"FAIL {p}" for p in problems) or "PASS")
    sys.exit(bool(problems))
