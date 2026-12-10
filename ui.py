import html
import re
from pathlib import Path
from urllib.parse import urlparse

import streamlit as st

TONE_OPTIONS = [
    "Persuasive & Commercial",
    "Trendy & Casual",
    "Minimalist & Luxury",
    "Technical & Informative",
]

PRESETS = {
    "⌚ Titan Watch": {
        "product_name": "Titan Rose Gold Analog Watch White Dial",
        "features": (
            "Rose gold-tone stainless steel case and strap, crisp white dial with "
            "day-date display, mineral glass, water-resistant everyday dress watch."
        ),
        "seo_keywords": "Titan rose gold watch, white dial analog watch, day date wristwatch",
        "market": "India",
        "tone": "Minimalist & Luxury",
    },
    "🧴 Face Cleanser": {
        "product_name": "Lumière Silk Face Cleanser",
        "features": (
            "Gentle pH-balanced daily gel-to-milk facial cleanser formulated for sensitive skin; "
            "removes light makeup and daily buildup without stripping moisture."
        ),
        "seo_keywords": "gentle face cleanser, sensitive skin face wash, hydrating facial cleanser",
        "market": "United States",
        "tone": "Minimalist & Luxury",
    },
    "🎧 Wireless Earbuds": {
        "product_name": "wireless earphones",
        "features": (
            "Active noise cancellation, Bluetooth 5.3, compact pocket charging case, "
            "clear call microphones, sweat-resistant design for commuting and workouts."
        ),
        "seo_keywords": "wireless earbuds, Bluetooth earphones, ANC earbuds",
        "market": "India",
        "tone": "Technical & Informative",
    },
}

_SECTION_HEADING_RE = re.compile(r"^(?:#{2,3})\s*(10|[1-9])\.\s*(.+?)\s*$", re.MULTILINE)
_TRAILING_CHAR_NOTE_RE = re.compile(r"\s*\(\s*\d+\s*(?:chars?|characters?)\s*\)\s*$", re.IGNORECASE)
_LEADING_LABEL_RE = re.compile(
    r"^(?:[-*>\s]+)?(?:\*\*)?(?:SEO-Optimized Product Title|Product Title|Title|Meta Description)(?:\*\*)?\s*:\s*",
    re.IGNORECASE,
)


def load_css() -> None:
    """Load custom vibrant SaaS design tokens and component styles from styles.css."""
    css_path = Path(__file__).resolve().parent / "styles.css"
    if css_path.exists():
        css_text = css_path.read_text(encoding="utf-8")
        st.markdown(f"<style>{css_text}</style>", unsafe_allow_html=True)


def _safe_http_url(url: str) -> str:
    """Allow only http/https URLs in rendered HTML links."""
    parsed = urlparse((url or "").strip())
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return html.escape(url.strip(), quote=True)
    return "#"


def render_hero_header(model_name: str, tavily_connected: bool) -> None:
    """Render the vibrant gradient hero banner with friendly status pills."""
    safe_model = html.escape(model_name)
    tavily_class = "glass-pill--ok" if tavily_connected else "glass-pill--warn"
    tavily_dot = "status-dot--ok" if tavily_connected else "status-dot--warn"
    tavily_label = "⚡ Live Web Search Ready" if tavily_connected else "⚠️ Search Key Needed"

    st.markdown(
        (
            '<div class="hero-bar">'
            '<div class="hero-left">'
            '<div class="hero-eyebrow">✨ AI E-Commerce Studio · Live Market Research</div>'
            '<h1 class="hero-title">AI Product Description &amp; SEO Generator</h1>'
            '<p class="hero-subtitle">Upload a product photo or enter a name to instantly get '
            'ready-to-publish titles, descriptions, keywords, real buyer reviews, and competitor prices.</p>'
            '</div>'
            '<div class="hero-right">'
            f'<span class="glass-pill" title="Active model: {safe_model}">'
            '<span class="status-dot status-dot--indigo"></span>Powered by Gemini</span>'
            f'<span class="glass-pill {tavily_class}">'
            f'<span class="status-dot {tavily_dot}"></span>{tavily_label}</span>'
            '</div>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )


def render_empty_state() -> None:
    """Render a colorful 3-card onboarding guide before the first generation runs."""
    st.markdown(
        (
            '<div class="empty-state">'
            '<h3 class="empty-state-title">Everything you need to launch a product listing</h3>'
            '<p class="empty-state-desc">Follow the simple steps on the left to build ready-to-publish '
            'store copy and verified market research in seconds.</p>'
            '<div class="empty-grid">'
            '<div class="empty-step-card empty-step-card--indigo">'
            '<span class="empty-icon-badge empty-icon-badge--indigo">📸</span>'
            '<h4 class="empty-step-title">Upload or Type</h4>'
            '<p class="empty-step-desc">Drop product photos or type any item name.</p>'
            '</div>'
            '<div class="empty-step-card empty-step-card--emerald">'
            '<span class="empty-icon-badge empty-icon-badge--emerald">🌐</span>'
            '<h4 class="empty-step-title">Live Market Check</h4>'
            '<p class="empty-step-desc">Automatically checks real web listings, reviews, and alternatives.</p>'
            '</div>'
            '<div class="empty-step-card empty-step-card--pink">'
            '<span class="empty-icon-badge empty-icon-badge--pink">🚀</span>'
            '<h4 class="empty-step-title">Copy &amp; Publish</h4>'
            '<p class="empty-step-desc">Get SEO titles, bullet points, keywords, and a competitor table ready to export.</p>'
            '</div>'
            '</div>'
            '<div class="empty-callout">👈 New here? Click any Quick Example on the left and hit Generate to see it in action.</div>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )


def render_kpi_strip(
    model_name: str,
    image_count: int,
    kept_count: int,
    raw_count: int,
    market_text: str,
) -> None:
    """Render 4 color-coded KPI metric cards above the tabbed workspace."""
    safe_model = html.escape(model_name)
    safe_market = html.escape(market_text or "India")
    sources_ratio = f"{kept_count} / {raw_count}" if raw_count else f"{kept_count} / 0"

    st.markdown(
        (
            '<div class="kpi-grid">'
            '<div class="kpi-card kpi-card--indigo">'
            '<div class="kpi-top"><span class="kpi-icon">🤖</span><span class="kpi-label">AI Engine</span></div>'
            f'<div class="kpi-value kpi-value--mono" title="{safe_model}">{safe_model}</div>'
            '</div>'
            '<div class="kpi-card kpi-card--pink">'
            '<div class="kpi-top"><span class="kpi-icon">📸</span><span class="kpi-label">Photos Analyzed</span></div>'
            f'<div class="kpi-value kpi-value--mono">{image_count}</div>'
            '</div>'
            '<div class="kpi-card kpi-card--emerald">'
            '<div class="kpi-top"><span class="kpi-icon">🔎</span><span class="kpi-label">Live Sources Checked</span></div>'
            f'<div class="kpi-value kpi-value--mono">{sources_ratio}</div>'
            '</div>'
            '<div class="kpi-card kpi-card--amber">'
            '<div class="kpi-top"><span class="kpi-icon">🌍</span><span class="kpi-label">Target Market</span></div>'
            f'<div class="kpi-value" title="{safe_market}">{safe_market}</div>'
            '</div>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )


def parse_report_sections(report_text: str) -> tuple[str, dict[int, dict[str, str]], bool]:
    """
    Parse Gemini's 10-section Markdown output into numbered sections (1..10).
    Returns (preamble, sections_dict, is_structured).
    """
    text = (report_text or "").strip()
    if not text:
        return "", {}, False

    matches = list(_SECTION_HEADING_RE.finditer(text))
    if not matches:
        return text, {}, False

    preamble = text[: matches[0].start()].strip()
    sections: dict[int, dict[str, str]] = {}

    for idx, match in enumerate(matches):
        sec_num = int(match.group(1))
        sec_title = match.group(2).strip()
        body_start = match.end()
        body_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[body_start:body_end].strip()

        if sec_num in sections or sec_num < 1 or sec_num > 10:
            return text, {}, False

        sections[sec_num] = {
            "heading": f"{sec_num}. {sec_title}",
            "body": body,
        }

    is_structured = len(sections) >= 7 and any(n in sections for n in range(1, 7))
    return preamble, sections, is_structured


def extract_copy_text(body: str) -> str | None:
    """Extract a clean single-copy string from section 1 or 5 for character-length checks."""
    if not body:
        return None
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        line = _LEADING_LABEL_RE.sub("", line).strip()
        line = _TRAILING_CHAR_NOTE_RE.sub("", line).strip()
        line = line.strip("`*_\"'“”")
        if not line:
            continue
        lower = line.lower()
        if any(lower.startswith(prefix) for prefix in ("note:", "cannot ", "unable ", "insufficient ")):
            return None
        if 4 <= len(line) <= 260:
            return line
        return None
    return None


def _char_badge_html(char_count: int, target_min: int, target_max: int) -> str:
    """Return an HTML character-count badge indicating whether SEO length is ideal."""
    if target_min <= char_count <= target_max:
        return f'<span class="char-badge char-badge--ok">{char_count} / {target_max} chars ✓ Ideal length</span>'
    if char_count > target_max:
        return f'<span class="char-badge char-badge--warn">{char_count} / {target_max} chars · Trim slightly</span>'
    return f'<span class="char-badge char-badge--warn">{char_count} / {target_max} chars · A bit short</span>'


def render_section_block(
    section: dict[str, str],
    char_target: tuple[int, int] | None = None,
    wrapped_card: bool = False,
) -> None:
    """Render an individual parsed section with optional mini-card framing and SEO badge."""
    heading_html = html.escape(section["heading"])
    badge_html = ""
    if char_target is not None:
        copy_value = extract_copy_text(section["body"])
        if copy_value is not None:
            badge_html = _char_badge_html(len(copy_value), char_target[0], char_target[1])

    def _draw_content() -> None:
        st.markdown(
            (
                '<div class="seo-block-header">'
                f'<h4 class="seo-block-title">{heading_html}</h4>'
                f'{badge_html}'
                '</div>'
            ),
            unsafe_allow_html=True,
        )
        if section["body"]:
            st.markdown(section["body"])
        else:
            st.caption("No content returned for this section.")

    if wrapped_card:
        with st.container(border=True):
            _draw_content()
    else:
        _draw_content()


def render_evidence_cards(search_results: list[dict]) -> None:
    """Render candidate Tavily sources as white cards with colored left category borders."""
    if not search_results:
        st.info(
            "No live source links were returned. External claims, prices, and reviews are not verified in this report."
        )
        return

    cards_html = ['<div class="evidence-grid">']
    for item in search_results:
        task = (item.get("task") or "product").lower()
        if task not in ("product", "reviews", "alternatives"):
            task = "product"
        task_label = html.escape(task.title())
        score = item.get("relevance_score", 0)
        url = item.get("url", "")
        safe_url = _safe_http_url(url)
        domain = urlparse(url).netloc.lower().removeprefix("www.") or "web source"
        safe_domain = html.escape(domain)
        raw_title = (item.get("title") or "Untitled source").strip()
        safe_title = html.escape(raw_title)

        snippet_clean = " ".join((item.get("content") or "").split())
        if len(snippet_clean) > 175:
            snippet_clean = snippet_clean[:172].rstrip() + "..."
        safe_snippet = html.escape(snippet_clean or "No snippet preview available.")

        cards_html.append(
            (
                f'<div class="evidence-card evidence-card--{task}">'
                '<div class="evidence-card-meta">'
                '<div class="evidence-pills-left">'
                f'<span class="task-pill task-pill--{task}">{task_label}</span>'
                f'<span class="domain-pill">{safe_domain}</span>'
                '</div>'
                f'<span class="score-pill">Match: {score}</span>'
                '</div>'
                f'<a class="evidence-title" href="{safe_url}" target="_blank" rel="noopener noreferrer">{safe_title}</a>'
                f'<p class="evidence-snippet">{safe_snippet}</p>'
                '</div>'
            )
        )
    cards_html.append("</div>")
    st.markdown("".join(cards_html), unsafe_allow_html=True)
    st.caption(
        "These sources passed a basic relevance filter, not a fact-check. "
        "Open the pages before relying on specific prices, ratings, or product claims."
    )


def render_footer() -> None:
    """Render the friendly footer verification reminder."""
    st.markdown(
        (
            '<div class="app-footer">'
            '<span>AI-generated content can be inaccurate. Verify product claims, prices, '
            'review wording, ratings, and source pages before publishing or presenting results.</span>'
            '<span class="app-footer-tag">✨ AI E-Commerce Studio</span>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )
