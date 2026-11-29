"""Substack API 示例（Substack API in Python）。

  python main.py search technology --out newsletters.csv                   # 搜专栏 / search newsletters
  python main.py newsletter https://astralcodexten.substack.com            # 专栏资料 / newsletter profile
  python main.py posts https://astralcodexten.substack.com --out posts.csv # 文章列表 / posts
  python main.py post "<文章链接>" --out post.json                         # 单篇文章 / post
  python main.py comments "<文章链接>" --out comments.csv                  # 文章评论 / comments
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜专栏 / search newsletters")
    s.add_argument("keyword")
    n = sub.add_parser("newsletter", help="专栏资料 / newsletter profile")
    n.add_argument("url")
    po = sub.add_parser("posts", help="专栏的文章列表 / a newsletter's posts")
    po.add_argument("url")
    pos = sub.add_parser("post", help="单篇文章 / one post")
    pos.add_argument("url")
    c = sub.add_parser("comments", help="文章评论 / comments on a post")
    c.add_argument("url")
    for x in (s, n, po, pos, c):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "newsletter":
        rows, charged = fetch("publication", {"url": a.url})
    elif a.cmd == "posts":
        rows, charged = fetch("publication_posts", {"url": a.url})
    elif a.cmd == "post":
        rows, charged = fetch("post", {"url": a.url})
    else:
        rows, charged = fetch("comments", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
