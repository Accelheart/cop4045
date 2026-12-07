# Lance Van
# COP 4045 - Homework 4, Problem 5: Web Comment Board Application

import csv
import os
import re
from collections import Counter
from datetime import datetime
from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "cop4045-comment-board-secret")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COMMENTS_FILE = os.path.join(BASE_DIR, "comments.csv")
CSV_FIELDS = ["author", "timestamp", "comment", "hashtags"]


def ensure_csv_exists() -> None:
    """Create the CSV file with headers if it does not already exist."""
    if not os.path.exists(COMMENTS_FILE):
        with open(COMMENTS_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            writer.writeheader()


def split_hashtags(hashtags_str: str) -> list[str]:
    """Split stored comma-separated hashtags into a list of individual tags."""
    if not hashtags_str:
        return []
    return [tag.strip() for tag in hashtags_str.split(",") if tag.strip()]


def load_comments() -> list[dict]:
    """Read all saved comments from the local CSV file."""
    ensure_csv_exists()
    comments = []
    with open(COMMENTS_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_tags = row.get("hashtags", "")
            comments.append({
                "author": row.get("author", ""),
                "timestamp": row.get("timestamp", ""),
                "comment": row.get("comment", ""),
                "hashtags": raw_tags,
                "hashtags_list": split_hashtags(raw_tags),
            })
    return comments


def save_comment(author: str, comment_text: str, hashtags: str) -> None:
    """Append a new comment record with date and time to the local CSV file."""
    ensure_csv_exists()
    timestamp = datetime.now().strftime("%m/%d/%Y %I:%M%p").replace(" 0", " ")
    with open(COMMENTS_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writerow({
            "author": author,
            "timestamp": timestamp,
            "comment": comment_text,
            "hashtags": hashtags,
        })


def normalize_hashtags(raw_hashtags: str) -> str:
    """Format comma- or space-separated hashtags as '#Tag1,#Tag2'."""
    if not raw_hashtags.strip():
        return ""
    tokens = re.split(r"[\s,]+", raw_hashtags.strip())
    cleaned = []
    seen = set()
    for token in tokens:
        tag = token.strip()
        if not tag:
            continue
        if not tag.startswith("#"):
            tag = f"#{tag}"
        if tag.lower() not in seen:
            seen.add(tag.lower())
            cleaned.append(tag)
    return ",".join(cleaned)


def get_trending_hashtags(comments: list[dict], limit: int = 8) -> list[tuple[str, int]]:
    """Return the most frequently used hashtags across all comments."""
    counts: Counter[str] = Counter()
    display_map: dict[str, str] = {}
    for post in comments:
        for tag in post["hashtags_list"]:
            key = tag.lower()
            counts[key] += 1
            if key not in display_map:
                display_map[key] = tag
    return [(display_map[key], count) for key, count in counts.most_common(limit)]


def filter_comments(comments: list[dict], search_text: str, search_author: str) -> list[dict]:
    """Filter comments by search terms (words/hashtags) and/or author."""
    results = comments

    if search_text:
        terms = [t.lower() for t in re.split(r"[\s,]+", search_text.strip()) if t]
        filtered = []
        for post in results:
            searchable = f"{post['comment']} {post['hashtags']}".lower()
            if all(term in searchable for term in terms):
                filtered.append(post)
        results = filtered

    if search_author:
        author_lower = search_author.strip().lower()
        results = [
            post for post in results
            if author_lower in post["author"].lower()
        ]

    return results


@app.route("/", methods=["GET", "POST"])
def index():
    """Main comment board page: post new comments, search, and view all posts."""
    error = None

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if username:
            session["username"] = username
        else:
            username = session.get("username", "").strip()

        comment_text = request.form.get("comment", "").strip()
        hashtags = normalize_hashtags(request.form.get("hashtags", ""))

        if not username:
            error = "Please enter a User Name before posting."
        elif not comment_text:
            error = "Please enter a comment before submitting."
        else:
            save_comment(username, comment_text, hashtags)
            return redirect(url_for("index"))

    comments = load_comments()
    trending_tags = get_trending_hashtags(comments)
    comments.reverse()

    return render_template(
        "comments.html",
        username=session.get("username", ""),
        comments=comments,
        total_count=len(comments),
        trending_tags=trending_tags,
        error=error,
    )


@app.route("/search", methods=["GET", "POST"])
def search():
    """Search results page: displays matching comments and the search form."""
    search_text = request.values.get("search_text", "").strip()
    search_author = request.values.get("author", "").strip()

    all_comments = load_comments()
    trending_tags = get_trending_hashtags(all_comments)
    matched_comments = filter_comments(all_comments, search_text, search_author)
    matched_comments.reverse()

    return render_template(
        "search.html",
        username=session.get("username", ""),
        comments=matched_comments,
        total_count=len(all_comments),
        search_text=search_text,
        search_author=search_author,
        trending_tags=trending_tags,
    )


if __name__ == "__main__":
    app.run(debug=True)
