# -*- coding: utf-8 -*-
import re
from datetime import date
from pathlib import Path

from src.content import Article, render_markdown
from src.render import render_site


def _article(slug="sample", category="recipes", title="題名", body="本文です。", **kwargs):
    defaults = dict(
        slug=slug,
        title=title,
        description="説明文です。",
        category=category,
        published=date(2026, 8, 1),
        updated=None,
        tags=("自動化",),
        time_required="30分" if category == "recipes" else None,
        cost="無料" if category == "recipes" else None,
        body_html=render_markdown(body),
        source_path=Path(f"content/{category}/{slug}.md"),
    )
    defaults.update(kwargs)
    return Article(**defaults)


def test_index_contains_site_name_and_article_titles():
    pages = render_site([_article(title="レシピ1")])
    assert "AIで稼げるか、やってみた" in pages["index.html"]
    assert "レシピ1" in pages["index.html"]


def test_article_page_contains_title_and_body():
    pages = render_site([_article(title="固有の題名", body="固有の本文")])
    html = pages["recipes/sample/index.html"]
    assert "固有の題名" in html
    assert "固有の本文" in html


def test_article_page_has_canonical_and_ogp():
    pages = render_site([_article()])
    html = pages["recipes/sample/index.html"]
    assert '<link rel="canonical" href="https://ai-tsukaikata.com/recipes/sample/">' in html
    assert 'property="og:url" content="https://ai-tsukaikata.com/recipes/sample/"' in html
    assert 'property="og:type" content="article"' in html


def test_title_is_escaped():
    pages = render_site([_article(title="A <script>alert(1)</script> B")])
    html = pages["recipes/sample/index.html"]
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;" in html


def test_body_html_is_not_escaped():
    pages = render_site([_article(body="**強調**")])
    assert "<strong>強調</strong>" in pages["recipes/sample/index.html"]


def test_recipe_meta_is_shown():
    pages = render_site([_article()])
    html = pages["recipes/sample/index.html"]
    assert "かかる時間" in html
    assert "30分" in html


def test_page_has_no_recipe_meta():
    pages = render_site([_article(slug="about", category="pages")])
    html = pages["about/index.html"]
    assert "かかる時間" not in html


def test_list_page_is_generated_for_non_empty_category():
    pages = render_site([_article()])
    assert "recipes/index.html" in pages


def test_list_page_is_not_generated_for_empty_category():
    pages = render_site([_article()])
    assert "tools/index.html" not in pages


def test_nav_omits_empty_category():
    pages = render_site([_article()])
    assert 'href="/recipes/"' in pages["index.html"]
    assert 'href="/tools/"' not in pages["index.html"]


def test_pages_are_not_listed_on_index():
    pages = render_site([_article(slug="about", category="pages", title="固定ページの題名")])
    assert "固定ページの題名" not in pages["index.html"]
    assert 'href="/about/"' in pages["index.html"]  # フッタのリンクとしては出る


def test_output_paths_use_trailing_slash_structure():
    pages = render_site([_article(), _article(slug="about", category="pages")])
    assert set(pages) == {
        "index.html",
        "recipes/index.html",
        "recipes/sample/index.html",
        "about/index.html",
        "search/index.html",   # サイト内検索（2026-09-20）。記事が何本でも必ず出る
    }


def test_copy_script_is_loaded_with_defer():
    """指示文のコピーボタンは JS で足す。defer にして描画を止めない。"""
    pages = render_site([_article()])
    html = pages["recipes/sample/index.html"]
    assert '<script src="/static/js/copy.js" defer></script>' in html


def test_japanese_date_format():
    pages = render_site([_article(published=date(2026, 8, 1))])
    assert "2026年8月1日" in pages["recipes/sample/index.html"]


def _news_top():
    from datetime import datetime
    from src.news import JST, NewsItem
    item = NewsItem(
        uid="n1", source_id="openai-news",
        title="New ways to learn", url="https://example.com/post",
        vendor="OpenAI", label="OpenAI News", importance="major",
        published=datetime(2026, 8, 4, 9, 0, tzinfo=JST),
        summary_ja="1行目\n2行目\n3行目",
        icon_code="O", icon_color="#10A37F",
    )
    return {
        "top": {
            "announcements": [item],
            "model_groups": [{
                "label": "Claude Code", "vendor": "Anthropic", "count": 2,
                "latest_title": "v2.1.223",
                "latest_published": item.published,
            }],
            # 2026-08-13 の再構成後、トップが使うのはこちら（最新発表日の全件）
            "updates_day": {"label": "8月4日", "entries": [item]},
        },
        "archive": {"months": [("2026年8月", [item])]},
    }


def test_index_shows_news_section():
    """トップのアップデート欄は「最新の発表日の全件」（2026-08-13 再構成）。"""
    pages = render_site([_article()], news=_news_top())
    html = pages["index.html"]
    assert "AIアップデート — 8月4日の発表" in html
    assert "New ways to learn" in html
    assert "1行目" in html
    assert 'href="/news/"' in html


def test_news_page_is_rendered_with_months():
    pages = render_site([_article()], news=_news_top())
    html = pages["news/index.html"]
    assert "2026年8月" in html
    assert "New ways to learn" in html
    assert '<link rel="canonical" href="https://ai-tsukaikata.com/news/">' in html


def test_without_news_index_has_no_news_section():
    pages = render_site([_article()])
    assert "AIアップデート" not in pages["index.html"]
    assert "news/index.html" not in pages


def test_header_has_no_nav_links():
    """ヘッダーのナビは 2026-08-13 に廃止（カテゴリーボタンと重複するため）。
    ヘッダーに残るのはサイト名のリンクと、2026-09-20 に足した検索の窓（site-search）だけ。"""
    pages = render_site([_article()], news=_news_top())
    html = pages["recipes/sample/index.html"]
    header = html.split("</header>")[0]
    assert 'class="site-name"' in header
    assert "site-nav" not in header


def test_header_logo_sits_left_of_site_name():
    """サイト名の左にロボットのロゴ（2026-09-21 オーナー指示）。alt は空＝読み上げではサイト名だけ。"""
    pages = render_site([_article()])
    header = pages["recipes/sample/index.html"].split("</header>")[0]
    logo = '<img class="site-logo" src="/static/images/logo.png" alt="" width="34" height="34">'
    anchor = header.split('class="site-name"')[1]      # <title> のサイト名を見ないよう a 要素の中だけ見る
    assert logo in anchor
    assert anchor.index(logo) < anchor.index("AIで稼げるか、やってみた")


def test_card_shows_eyecatch_only_when_available():
    with_img = render_site([_article(slug="sample")], eyecatches={"sample"})
    without = render_site([_article(slug="sample")])
    assert "/static/images/eyecatch/sample.svg" in with_img["index.html"]
    assert "/static/images/eyecatch/sample.svg" not in without["index.html"]


def test_article_page_shows_eyecatch_banner():
    pages = render_site([_article(slug="sample")], eyecatches={"sample"})
    html = pages["recipes/sample/index.html"]
    assert 'class="eyecatch"' in html
    assert "/static/images/eyecatch/sample.svg" in html


def test_index_hero_has_illustration():
    pages = render_site([_article()])
    assert "/static/images/hero-photo.jpg" in pages["index.html"]


def test_every_page_has_favicon():
    pages = render_site([_article()])
    for name in ("index.html", "recipes/sample/index.html"):
        assert '<link rel="icon" href="/static/images/favicon.ico"' in pages[name]
        assert 'rel="apple-touch-icon"' in pages[name]


def test_news_vendor_icon_is_rendered():
    pages = render_site([_article()], news=_news_top())
    html = pages["index.html"]
    assert 'class="vdot"' in html
    assert "#10A37F" in html


def test_every_page_has_og_image():
    pages = render_site([_article()])
    for name in ("index.html", "recipes/sample/index.html"):
        html = pages[name]
        assert 'property="og:image" content="https://ai-tsukaikata.com/static/images/og-image.jpg"' in html
        assert 'name="twitter:card" content="summary_large_image"' in html


def test_scene_pages_are_generated_for_used_scenes():
    pages = render_site([_article(slug="a", scene="work"), _article(slug="b", scene="life")])
    assert "scenes/work/index.html" in pages
    assert "scenes/life/index.html" in pages
    assert "scenes/fun/index.html" not in pages


def test_scene_page_lists_only_its_own_articles():
    pages = render_site([
        _article(slug="a", title="仕事の記事", scene="work"),
        _article(slug="b", title="暮らしの記事", scene="life"),
    ])
    html = pages["scenes/work/index.html"]
    assert "仕事の記事" in html
    assert "暮らしの記事" not in html


def test_index_top_nav_hides_empty_scene_buttons():
    """カテゴリーボタン（2026-08-13）。記事の無い場面のボタンは出さない＝
    0本の場面ページは作られず404になるため。記事が入れば自動で現れる。"""
    pages = render_site([_article(slug="a", scene="money")])
    html = pages["index.html"]
    assert 'class="top-nav-pill" href="/scenes/money/"' in html
    assert ">稼ぎ方の調べもの</a>" in html
    assert 'href="/scenes/safety/"' not in html   # 記事0本 → ボタンごと隠す
    assert 'href="/recipes/"' in html             # 記事のあるカテゴリは出る
    assert ">深掘り記事</a>" not in html           # tools が0本ならボタンごと隠す
    # 旧デザインの場面カード節はもう無い
    assert "場面から探す" not in html


def test_money_scene_page_is_generated():
    pages = render_site([_article(slug="m", scene="money")])
    assert "稼ぎ方の調べもの" in pages["scenes/money/index.html"]


def test_index_top_nav_points_to_money_not_earn():
    pages = render_site([_article(slug="m", scene="money"), _article(slug="e", scene="earn")])
    html = pages["index.html"]
    assert 'class="top-nav-pill" href="/scenes/money/"' in html
    assert ">稼ぎ方の調べもの</a>" in html
    assert 'class="top-nav-pill" href="/scenes/earn/"' not in html


def test_index_top_nav_hides_money_until_it_has_articles():
    pages = render_site([_article(slug="e", scene="earn")])
    assert 'href="/scenes/money/"' not in pages["index.html"]


def test_money_and_earn_scene_headings_read_naturally():
    """「稼ぎ方の調べもので使う」のような不自然な見出しにしない（見直しの指摘 I-6）。"""
    pages = render_site([_article(slug="m", scene="money"), _article(slug="e", scene="earn")])
    money, earn = pages["scenes/money/index.html"], pages["scenes/earn/index.html"]
    assert '<h1 class="article-title">稼ぎ方の調べもの</h1>' in money
    assert "調べもので使う" not in money
    assert '<h1 class="article-title">副業の検証（過去の記事）</h1>' in earn
    assert "過去の記事）で使う" not in earn


def test_other_scene_headings_keep_the_old_form():
    pages = render_site([_article(slug="w", scene="work")])
    assert '<h1 class="article-title">仕事で使う</h1>' in pages["scenes/work/index.html"]


def test_earn_scene_is_labelled_as_past_articles():
    pages = render_site([_article(slug="e", scene="earn")])
    assert "副業の検証（過去の記事）" in pages["scenes/earn/index.html"]


def test_tools_button_left_the_top_nav_but_the_page_stays():
    """段1b（2026-11-28）＝深掘りは止めたので、トップのボタンからは外す。過去の記事のページは残す。"""
    pages = render_site([_article(slug="a", scene="work"),
                         _article(slug="t", category="tools")])
    assert 'class="top-nav-pill" href="/tools/"' not in pages["index.html"]
    assert "tools/t/index.html" in pages


def test_top_nav_order_puts_money_first():
    from src import config
    assert [i["label"] for i in config.TOP_NAV] == [
        "はじめての方へ", "稼ぎ方の調べもの", "AI詐欺を防ぐ", "最新アップデート情報", "AIで稼ぐ動画まとめ", "これまでの記事"]
    assert [i["url"] for i in config.TOP_NAV] == [
        "/guide/", "/scenes/money/", "/scenes/safety/", "/news/", "/videos/", "/recipes/"]


def test_hero_eyebrow_says_it_is_a_record():
    pages = render_site([_article(slug="m", scene="money")])
    assert "AIで稼ぐ試みを、そのまま記録する" in pages["index.html"]


def test_article_without_scene_still_renders():
    pages = render_site([_article(slug="a", scene=None)])
    assert "scenes/" not in "".join(k for k in pages)
    assert 'class="card-scene"' not in pages["index.html"]


def test_article_page_breadcrumb_has_scene():
    pages = render_site([_article(slug="a", scene="work")])
    assert 'href="/scenes/work/"' in pages["recipes/a/index.html"]


def test_checked_date_is_shown_on_the_page():
    article = _article(slug="start", category="pages", checked=date(2026, 8, 9))
    html = render_site([article])["start/index.html"]
    assert "2026年8月9日" in html
    assert "確認" in html


def test_no_checked_note_when_the_date_is_missing():
    html = render_site([_article(slug="start", category="pages")])["start/index.html"]
    assert "checked-note" not in html


def test_guide_appears_on_the_top_page_when_it_exists():
    html = render_site([_article(slug="guide", category="pages", title="はじめての方へ")])["index.html"]
    assert 'class="top-nav-pill" href="/guide/"' in html


def test_no_guide_link_when_the_page_is_missing():
    """ページが無いのにボタンを出すとリンク切れになる（既存の nav と同じ考え方）。"""
    html = render_site([_article(slug="about", category="pages")])["index.html"]
    assert 'href="/guide/"' not in html


def test_start_page_is_not_a_top_button_any_more():
    """段1b（2026-11-28）＝AIの道具の入れ方（/start/）は入口ページ /guide/ からたどる。"""
    html = render_site([_article(slug="start", category="pages")])["index.html"]
    assert 'class="top-nav-pill" href="/start/"' not in html

def _media():
    from datetime import datetime
    from src.news import JST, NewsItem
    item = NewsItem(
        uid="m1", source_id="media-x", title="生成AIの業務利用が拡大",
        url="https://example.com/media/1", vendor="架空メディア", label="架空メディア",
        importance="minor", published=datetime(2026, 8, 13, 8, 0, tzinfo=JST),
        summary_ja=None,
    )
    return {
        "top": {"label": "8月13日", "entries": [item]},
        "days": [("2026年8月13日", [item])],
    }


def test_index_shows_media_news_and_ainews_page():
    """メディアのAIニュース欄（2026-08-13）。見出し＋出典のみ・/ainews/ が生える。"""
    pages = render_site([_article()], media=_media())
    html = pages["index.html"]
    assert "8月13日のAIニュース" in html
    assert "生成AIの業務利用が拡大" in html
    assert "架空メディア" in html
    assert 'href="/ainews/"' in html
    archive = pages["ainews/index.html"]
    assert "2026年8月13日" in archive
    assert "https://example.com/media/1" in archive


def test_without_media_index_hides_the_section_and_page():
    """media_news.json が無い（トラッカー初回前）＝欄ごと出さない・/ainews/ も作らない。"""
    pages = render_site([_article()])
    assert "のAIニュース" not in pages["index.html"]
    assert "ainews/index.html" not in pages


def test_index_caps_articles_at_six():
    articles = [_article(slug=f"a{i}") for i in range(8)]
    pages = render_site(articles)
    html = pages["index.html"]
    assert 'href="/recipes/a5/"' in html
    assert 'href="/recipes/a6/"' not in html
    assert "すべてのレシピ" in html


# --- 場面の色分けと連載（2026-08-25 デザイン承認・提案A） ---


def test_every_scene_has_an_icon():
    """SCENES に場面を足してアイコンを忘れると、その場面の札だけ壊れる。
    アイキャッチのclass照合と同じ思想で、対応を機械で守る。"""
    from src import config
    assert set(config.SCENE_ICONS) == set(config.SCENES)


def test_card_scene_chip_carries_scene_class_and_icon():
    pages = render_site([_article(scene="earn")])
    html = pages["recipes/index.html"]
    assert "card-scene sc-earn" in html
    assert "scene-icon" in html


def test_series_card_shows_chip_and_article_shows_band():
    a1 = _article(slug="s1", title="連載1回目", series="テスト連載", series_no=1, series_total=2)
    a2 = _article(slug="s2", title="連載2回目", series="テスト連載", series_no=2, series_total=2)
    pages = render_site([a1, a2])
    assert "連載 テスト連載 第1回" in pages["recipes/index.html"]
    html1 = pages["recipes/s1/index.html"]
    assert "series-band" in html1
    assert "全2回の予定" in html1
    assert "この記事は第1回" in html1


def test_series_nav_links_only_to_published_rounds():
    """前後は実在する回だけ＝未公開の回へのリンク切れを構造的に作らない。"""
    a1 = _article(slug="s1", title="連載1回目", series="テスト連載", series_no=1)
    a2 = _article(slug="s2", title="連載2回目", series="テスト連載", series_no=2)
    pages = render_site([a1, a2])
    html1 = pages["recipes/s1/index.html"]
    html2 = pages["recipes/s2/index.html"]
    assert "/recipes/s2/" in html1 and "（第1回のため無し）" in html1
    assert "/recipes/s1/" in html2 and "（ここが最新回）" in html2


def test_plain_article_has_no_series_parts():
    pages = render_site([_article()])
    html = pages["recipes/sample/index.html"]
    assert "series-band" not in html
    assert "series-nav" not in html


# --- A8 のバナー広告（2026-11-05 オーナー指示＝PC用とスマホ用で分ける）---

PC_MEDIA = "(min-width: 768px)"
PHONE_MEDIA = "(max-width: 767.98px)"
PC_BANNER = "4BCGFM+84BVKQ+348+4SOKAP"  # 素材ID 004・300×250
PHONE_BANNER = "4BCGFM+84BVKQ+348+4SOCKX"  # 素材ID 003・100×60
TWO_H2 = "前置き。\n\n## 一つ目 {: .what }\n\n本文。\n\n## 二つ目 {: .need }\n\n本文。"
ONE_H2 = "前置き。\n\n## 一つ目 {: .what }\n\n本文。"


def _article_page(**kwargs):
    article = _article(**kwargs)
    return render_site([article])[article.output_path]


def _ad_templates(page):
    return re.findall(r'<template data-ad-media="([^"]+)">(.*?)</template>', page, re.S)


def test_each_ad_slot_offers_pc_and_phone_banners_separately():
    templates = _ad_templates(_article_page(body=ONE_H2))
    assert [media for media, _ in templates] == [PC_MEDIA, PHONE_MEDIA]
    pc_code, phone_code = templates[0][1], templates[1][1]
    assert PC_BANNER in pc_code and 'width="300" height="250"' in pc_code
    assert PHONE_BANNER in phone_code and 'width="100" height="60"' in phone_code


def test_ad_code_stays_inert_until_script_picks_one():
    """template の外に出ると隠した側の画像まで読み込まれ、表示回数が2倍に数えられる。"""
    page = _article_page(body=TWO_H2)
    outside = re.sub(r"<template.*?</template>", "", page, flags=re.S)
    assert "a8.net" not in outside


def test_every_ad_slot_is_labeled_as_ad():
    """広告表記は法的に必須。validate.py は本文しか見ないので、テンプレート側はここで守る。"""
    page = _article_page(body=TWO_H2)
    slots = page.count('class="ad-slot"')
    assert slots == 2
    assert page.count('<span class="ad-label">広告</span>') == slots


def test_middle_ad_sits_just_before_second_heading():
    page = _article_page(body=TWO_H2)
    first_h2 = page.index("一つ目")
    middle_ad = page.index('class="ad-slot"')
    second_h2 = page.index("二つ目")
    assert first_h2 < middle_ad < second_h2


def test_article_with_one_heading_gets_only_end_ad():
    page = _article_page(body=ONE_H2)
    assert page.count('class="ad-slot"') == 1
    assert page.index("本文。") < page.index('class="ad-slot"')


def test_tool_article_also_has_ads():
    assert 'class="ad-slot"' in _article_page(category="tools", body=TWO_H2)


def test_fixed_pages_have_no_ads():
    page = _article_page(slug="privacy", category="pages", body=TWO_H2)
    assert "a8.net" not in page
    assert "/static/js/ads.js" not in page


def test_ads_script_is_loaded_and_exists():
    assert '<script src="/static/js/ads.js" defer></script>' in _article_page(body=ONE_H2)
    assert (Path(__file__).resolve().parent.parent / "static/js/ads.js").is_file()
