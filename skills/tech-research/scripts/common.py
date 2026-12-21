"""Shared HTTP helpers for the collector scripts.

Collectors must never crash a research run, so these return (value, error) instead of raising.
"""
import datetime
import gzip
import json
import os
import urllib.error
import urllib.request

USER_AGENT = "tech-research-skill/1.0"


def get_text(url, timeout=20, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":  # the Stack Exchange API always gzips
                raw = gzip.decompress(raw)
            return raw.decode("utf-8", errors="replace"), None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:200]
        return None, f"HTTP {e.code} {e.reason} {body}".strip()
    except Exception as e:  # network errors, timeouts, bad URLs
        return None, f"{type(e).__name__}: {e}"


def get_json(url, timeout=20, headers=None):
    text, err = get_text(url, timeout, headers)
    if err:
        return None, err
    try:
        return json.loads(text), None
    except json.JSONDecodeError as e:
        return None, f"invalid JSON: {e}"


def today():
    return datetime.date.today().isoformat()


# --- Report language -------------------------------------------------------------------------
# Scripts whose output goes into the report take --lang (default: $RESEARCH_LANG, else "vi").

LANGS = ("vi", "en")

# Source labels, by language. Index i means the same label in every language.
LABELS = {
    "vi": ("Nhà cung cấp", "Cộng đồng", "Tài liệu chính thức", "Nghiên cứu", "Báo chí / tổng hợp"),
    "en": ("Vendor", "Community", "Official docs", "Research", "Press / roundup"),
}

STRINGS = {
    # sources_table.py --all
    "all_header": {"vi": "| # | Loại | Nhãn | Nguồn | Đơn vị / tác giả |",
                   "en": "| # | Kind | Label | Source | Publisher / author |"},
    "by_kind": {"vi": "Theo loại", "en": "By kind"},
    "by_label": {"vi": "Theo nhãn", "en": "By label"},
    "nlm_loaded": {"vi": "NotebookLM nạp thành công", "en": "Loaded into NotebookLM"},
    # sources_table.py (YouTube)
    "yt_header": {"vi": "| # | Video | Kênh | Người đăng ký | Lượt xem | Xem/Đăng ký | Thời lượng | Ngày đăng |",
                  "en": "| # | Video | Channel | Subscribers | Views | Views/Subs | Duration | Published |"},
    "not_sent": {"vi": "chưa gửi", "en": "not sent"},
    "videos_analyzed": {"vi": "Video được phân tích", "en": "Videos analyzed"},
    "videos": {"vi": "Video", "en": "Videos"},
    "from_channels": {"vi": "{n}, từ {c} kênh", "en": "{n}, from {c} channels"},
    "total_views": {"vi": "Tổng lượt xem", "en": "Total views"},
    "median": {"vi": "trung vị", "en": "median"},
    "median_ratio": {"vi": "Trung vị xem/đăng ký", "en": "Median views/subs"},
    "standout": {"vi": "nổi bật nhất", "en": "standout"},
    "videos_sent": {"vi": "video đã gửi", "en": "videos sent"},
    "scan": {"vi": "Quét tìm kiếm", "en": "Search scan"},
    "scan_detail": {"vi": "{s} ứng viên, {f} không đọc được", "en": "{s} candidates, {f} unreadable"},
    # metrics.py
    "no_data": {"vi": "không có dữ liệu", "en": "no data"},
    # sources_table.py --map-analysis
    "unverified": {"vi": "chưa xác minh", "en": "unverified"},
    "mapped_note": {"vi": "Số trích dẫn đã được đổi sang số [n] của báo cáo; dòng Citations ghi [số gốc→n].",
                    "en": "Citation numbers are renumbered to the report's [n]; Citations lines show [original→n]."},
    "metrics_header": {"vi": "| Công cụ | Sao GitHub | Push gần nhất | Issue + PR mở | Lượt tải 30 ngày | Ngày lấy |",
                       "en": "| Tool | GitHub stars | Last push | Open issues + PRs | Downloads (30 days) | Fetched |"},
    "days_90": {"vi": "90 ngày", "en": "90 days"},
}


def tr(key, lang="vi", **kw):
    text = STRINGS[key][lang if lang in LANGS else "vi"]
    return text.format(**kw) if kw else text


def add_lang_arg(parser):
    default = os.environ.get("RESEARCH_LANG", "vi")
    parser.add_argument("--lang", choices=LANGS, default=default if default in LANGS else "vi",
                        help="report language (default: $RESEARCH_LANG, else vi)")
