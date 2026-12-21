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
    "metrics_header": {"vi": "| Công cụ | Sao GitHub | Push gần nhất | Issue + PR mở | Lượt tải 30 ngày | Ngày lấy |",
                       "en": "| Tool | GitHub stars | Last push | Open issues + PRs | Downloads (30 days) | Fetched |"},
    "days_90": {"vi": "90 ngày", "en": "90 days"},
    # doctor.py
    "nothing_to_install": {"vi": "Không có gì để cài tự động.", "en": "Nothing to install automatically."},
    "will_run": {"vi": "Sẽ chạy các lệnh sau:", "en": "Will run these commands:"},
    "continue_prompt": {"vi": "Tiếp tục? [y/N] ", "en": "Continue? [y/N] "},
    "cancelled": {"vi": "Đã huỷ. Chạy lại với --yes nếu bạn đồng ý cài.",
                  "en": "Cancelled. Run again with --yes if you agree to install."},
    "command_failed": {"vi": "Lệnh trên lỗi, bỏ qua và chạy tiếp.", "en": "The command above failed, skipping it."},
    "login_yourself": {"vi": "Đăng nhập (cần bạn tự làm): `notebooklm login`, và tuỳ chọn `gh auth login`.",
                       "en": "Log in yourself: `notebooklm login`, and optionally `gh auth login`."},
    "python_fix": {"vi": "Cài Python 3.9 trở lên", "en": "Install Python 3.9 or later"},
    "nlm_logged_in": {"vi": "NotebookLM đã đăng nhập", "en": "NotebookLM logged in"},
    "playwright": {"vi": "Playwright (xuất ảnh infographic)", "en": "Playwright (infographic image export)"},
    "chrome": {"vi": "Chrome/Chromium (xuất ảnh infographic)", "en": "Chrome/Chromium (infographic image export)"},
    "chrome_fix": {"vi": "Cài Chrome, hoặc đặt CHROME_PATH, hoặc: playwright install chromium",
                   "en": "Install Chrome, or set CHROME_PATH, or: playwright install chromium"},
    "gh_logged_in": {"vi": "gh đã đăng nhập (tăng giới hạn số liệu GitHub)",
                     "en": "gh logged in (higher GitHub API limits)"},
    "missing": {"vi": "THIẾU", "en": "MISSING"},
    "optional": {"vi": "tuỳ chọn", "en": "optional"},
    "ready": {"vi": "Sẵn sàng.", "en": "Ready."},
    "not_ready": {"vi": "Còn thiếu mục bắt buộc, hãy sửa rồi chạy lại.",
                  "en": "Required items are missing. Fix them and run again."},
}


def tr(key, lang="vi", **kw):
    text = STRINGS[key][lang if lang in LANGS else "vi"]
    return text.format(**kw) if kw else text


def add_lang_arg(parser):
    default = os.environ.get("RESEARCH_LANG", "vi")
    parser.add_argument("--lang", choices=LANGS, default=default if default in LANGS else "vi",
                        help="report language (default: $RESEARCH_LANG, else vi)")
