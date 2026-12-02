from __future__ import annotations

import html
from pathlib import Path

import plotly.graph_objects as go
from plotly.offline import get_plotlyjs_version


ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
PINK = "#FF2A85"
PINK_LIGHT = "#F7B5CD"
INK = "#09090B"
MUTED = "#66636B"
WHITE = "#FFFFFF"
PLOTLY_JS_VERSION = get_plotlyjs_version()

PAGES = [
    ("index.html", "Home"),
    ("tickets.html", "Ticket demand"),
    ("fans.html", "Jerseys & new fans"),
    ("stars.html", "Global star power"),
]

OLD_PAGES = {
    "about.html",
    "clubs-dynamics.html",
    "explorer.html",
    "messi-impact.html",
    "scoring-xg.html",
}

SOURCES = {
    "mls_jerseys_2023": (
        "MLS: 2023 top-selling jerseys",
        "https://www.mlssoccer.com/news/mls-announces-top-25-selling-jerseys",
    ),
    "mls_arrowhead": (
        "MLS: 72,610 at Sporting KC–Inter Miami",
        "https://www.mlssoccer.com/news/historic-crowd-72k-attend-sporting-kc-vs-inter-miami-at-arrowhead-stadium",
    ),
    "mls_new_england": (
        "MLS: New England attendance record vs. Messi",
        "https://www.mlssoccer.com/news/new-england-revolution-set-attendance-record-as-lionel-messi-visits-gillette-stadium",
    ),
    "mls_chicago": (
        "MLS: Chicago and other Messi-era attendance records",
        "https://www.mlssoccer.com/news/chicago-fire-fc-set-club-attendance-record-vs-inter-miami-cf",
    ),
    "mls_attendance_2024": (
        "MLS: 2024 regular-season attendance record",
        "https://www.mlssoccer.com/news/mls-sets-all-time-record-for-regular-season-attendance",
    ),
    "fos_subscribers": (
        "Front Office Sports: Season Pass sign-ups around Messi's debut",
        "https://frontofficesports.com/article/messis-miami-debut-drove-110000-new-mls-season-pass-subscribers/",
    ),
    "mls_2026_signings": (
        "MLS: Major newcomers in the 2026 summer window",
        "https://www.mlssoccer.com/news/griezmann-lewandowski-more-11-biggest-mls-newcomers-this-summer",
    ),
    "mls_2026_stars": (
        "MLS: Players to know for the 2026 season",
        "https://www.mlssoccer.com/news/mls-restart-26-players-to-know-for-the-2026-season",
    ),
    "cnbc_ticket_prices": (
        "CNBC: Messi's impact on single-game ticket prices",
        "https://news.google.com/search?q=%22With+Lionel+Messi+playing+soccer+in+the+U.S.%22+CNBC",
    ),
    "sold_out_baltimore": (
        "Baltimore Sun: Sold-out Messi match in Baltimore",
        "https://news.google.com/search?q=%22Lionel+Messi+gives+fans+what+they+want+in+sold-out+Baltimore+match%22",
    ),
    "mls_miami_signings": (
        "MLS: Sergio Busquets signs with Inter Miami",
        "https://www.mlssoccer.com/news/sergio-busquets-signs-with-inter-miami",
    ),
    "mls_world_signings": (
        "MLS: Luis Suárez joins Inter Miami for 2024",
        "https://www.mlssoccer.com/news/reports-luis-suarez-to-reunite-with-lionel-messi-at-inter-miami",
    ),
    "mls_giroud": (
        "MLS: Olivier Giroud signs for LAFC",
        "https://www.mlssoccer.com/news/olivier-giroud-signs-for-lafc-reunites-with-hugo-lloris",
    ),
    "mls_reus": (
        "MLS: Marco Reus signs with LA Galaxy",
        "https://www.mlssoccer.com/news/la-galaxy-sign-german-star-marco-reus",
    ),
    "mls_2025_arrivals": (
        "MLS: Thomas Müller and Son Heung-min coverage",
        "https://news.google.com/search?q=site%3Amlssoccer.com+Thomas+M%C3%BCller+Son+Heung-min+MLS+sign",
    ),
}

# Reported match crowds, all from official MLS match coverage.
ATTENDANCE = [
    {
        "date": "Oct 4, 2023",
        "match": "Chicago Fire vs. Inter Miami",
        "venue": "Soldier Field",
        "attendance": 62124,
        "source": "mls_chicago",
    },
    {
        "date": "Apr 13, 2024",
        "match": "Sporting KC vs. Inter Miami",
        "venue": "Arrowhead Stadium",
        "attendance": 72610,
        "source": "mls_arrowhead",
    },
    {
        "date": "Apr 27, 2024",
        "match": "New England vs. Inter Miami",
        "venue": "Gillette Stadium",
        "attendance": 65612,
        "source": "mls_new_england",
    },
    {
        "date": "Mar 7, 2026",
        "match": "D.C. United vs. Inter Miami",
        "venue": "M&T Bank Stadium",
        "attendance": 72026,
        "source": "mls_chicago",
    },
    {
        "date": "Apr 18, 2026",
        "match": "Colorado Rapids vs. Inter Miami",
        "venue": "Empower Field at Mile High",
        "attendance": 75824,
        "source": "mls_chicago",
    },
    {
        "date": "May 9, 2026",
        "match": "Toronto FC vs. Inter Miami",
        "venue": "BMO Field",
        "attendance": 44828,
        "source": "mls_chicago",
    },
]

JERSEY_RANKS_2023 = [
    ("Lionel Messi", 1),
    ("João Klauss", 2),
    ("Hany Mukhtar", 3),
    ("Sebastián Driussi", 4),
    ("Carlos Vela", 5),
    ("Jordan Morris", 6),
    ("Raúl Ruidíaz", 7),
    ("Thiago Almada", 8),
    ("Eduard Löwen", 9),
    ("Cristian Roldan", 10),
]

SIGNUPS = [
    ("July 20, 2023", 6143, "The day before Messi's MLS debut"),
    ("July 21, 2023", 110000, "More than 110,000 sign-ups on debut day"),
]

# Illustrative set of high-profile international arrivals, not a census.
STAR_ARRIVALS = [
    (2023, "Sergio Busquets", "Inter Miami"),
    (2023, "Jordi Alba", "Inter Miami"),
    (2024, "Luis Suárez", "Inter Miami"),
    (2024, "Olivier Giroud", "LAFC"),
    (2024, "Marco Reus", "LA Galaxy"),
    (2025, "Thomas Müller", "Vancouver Whitecaps"),
    (2025, "Son Heung-min", "LAFC"),
    (2026, "Antoine Griezmann", "Orlando City"),
    (2026, "Robert Lewandowski", "Chicago Fire"),
    (2026, "Casemiro", "Inter Miami"),
    (2026, "James Rodríguez", "Minnesota United"),
]


STYLE = """
<style>
  :root{--ink:#09090b;--muted:#66636b;--pink:#ff2a85;--pink-soft:#f7b5cd;--paper:#fff8fb;--line:#eadce3;--white:#fff}
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--paper);color:var(--ink);font-family:Impact,"Arial Narrow",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
  a{color:inherit}
  .site-header{position:sticky;top:0;z-index:10;background:var(--ink);color:var(--white);border-bottom:4px solid var(--pink)}
  .nav-wrap{width:min(1200px,calc(100% - 36px));min-height:70px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:22px}
  .brand{font-size:15px;line-height:1;text-decoration:none;letter-spacing:.07em;font-weight:950}
  .brand b{color:var(--pink);font-size:20px}
  .nav-links{display:flex;gap:7px;overflow-x:auto}
  .nav-links a{padding:10px 13px;border-radius:999px;color:#eee;font:750 12px/1.1 Arial,sans-serif;text-decoration:none;white-space:nowrap}
  .nav-links a:hover,.nav-links a[aria-current=page]{background:var(--pink);color:#fff}
  main{min-height:70vh}
  .wrap{width:min(1120px,calc(100% - 38px));margin:auto}
  .hero{position:relative;overflow:hidden;padding:70px 0 42px}
  .hero-home{min-height:565px;background:var(--ink);color:var(--white)}
  .hero-home:before{content:"";position:absolute;inset:auto -12% -40% 24%;height:90%;background:radial-gradient(ellipse at center,rgba(255,42,133,.25),transparent 65%);pointer-events:none}
  .hero-grid{position:relative;display:grid;grid-template-columns:1.15fr .85fr;align-items:center;gap:20px}
  .eyebrow{display:inline-flex;align-items:center;gap:9px;color:var(--pink);font:900 11px/1 Arial,sans-serif;letter-spacing:.19em;text-transform:uppercase}
  .eyebrow:before{content:"";width:23px;height:4px;background:currentColor}
  h1,h2,h3,p{margin-top:0}
  h1{max-width:780px;margin:17px 0;font-size:clamp(48px,8vw,100px);line-height:.88;letter-spacing:-.045em;text-transform:uppercase}
  h1 .pink{color:var(--pink)}
  h2{margin:8px 0 10px;font-size:clamp(27px,4vw,43px);line-height:.98;text-transform:uppercase;letter-spacing:-.025em}
  h3{margin:0 0 8px;font-size:20px;text-transform:uppercase}
  p{font:15px/1.7 Arial,sans-serif;color:#414047}
  .hero-home p{max-width:560px;color:#d9d4da;font-size:17px}
  .hero-art{width:min(100%,440px);justify-self:center;filter:drop-shadow(0 26px 34px rgba(255,42,133,.23));transform:rotate(2deg)}
  .hero-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
  .button{display:inline-flex;align-items:center;gap:9px;padding:13px 18px;background:var(--pink);border:2px solid var(--pink);border-radius:4px;color:#fff;font:900 12px Arial,sans-serif;letter-spacing:.07em;text-decoration:none;text-transform:uppercase;transition:transform .18s,background .18s}
  .button:hover{transform:translateY(-3px);background:#d90062}
  .button-outline{background:transparent;color:#fff;border-color:#fff}
  .section-hero{padding:55px 0 18px}
  .section-hero h1{font-size:clamp(44px,7vw,76px)}
  .dek{max-width:780px;color:#514c54;font-size:17px}
  .kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px;margin:25px 0 35px}
  .kpi{position:relative;min-height:145px;padding:19px;border:1px solid var(--line);border-top:5px solid var(--pink);background:#fff;box-shadow:0 10px 26px rgba(15,8,14,.06);text-align:left;cursor:pointer;transition:transform .2s,box-shadow .2s}
  .kpi:hover,.kpi:focus-visible{transform:translateY(-4px);box-shadow:0 18px 34px rgba(15,8,14,.12);outline:2px solid var(--pink)}
  .kpi-label{font:900 10px Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .kpi-value{display:block;margin:10px 0 6px;font-size:clamp(29px,4vw,44px);line-height:.94}
  .kpi-note{font:12px/1.45 Arial,sans-serif;color:#746e76}
  .kpi-detail{display:none;margin-top:12px;padding-top:10px;border-top:1px solid var(--line);font:12px/1.5 Arial,sans-serif}
  .kpi[aria-expanded=true] .kpi-detail{display:block}
  .kpi-detail a{color:#bd0757;font-weight:700}
  .section{padding:22px 0 35px}
  .section-head{display:flex;justify-content:space-between;align-items:end;gap:25px;margin-bottom:15px}
  .section-head p{max-width:540px;margin:0;color:var(--muted);font-size:13px}
  .chart-card{padding:10px 12px 0;border:1px solid var(--line);background:#fff;box-shadow:0 12px 35px rgba(15,8,14,.06)}
  .plotly-graph-div{width:100%!important}
  .chart-caption{display:flex;gap:7px;flex-direction:column;padding:11px 15px 15px;border-top:1px solid #f1e7ec;color:var(--muted);font:11px/1.55 Arial,sans-serif}
  .chart-caption a,.source-list a{color:#ad064f;font-weight:750}
  .insight{margin:14px 0;padding:16px 18px;border-left:5px solid var(--pink);background:#fff;font:14px/1.65 Arial,sans-serif}
  .insight strong{color:var(--ink)}
  .callout-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0 28px}
  .callout{padding:20px;border:1px solid var(--line);background:#fff}
  .callout-number{display:block;margin:6px 0;color:var(--pink);font-size:clamp(28px,5vw,47px);line-height:.95}
  .callout p{margin:0;font-size:13px}
  .source-list{padding:0;list-style:none;font:12px/1.8 Arial,sans-serif}
  .source-list li{margin:4px 0}
  .source-note{padding:14px 16px;border:1px solid #f4c5d8;background:#fff0f6;color:#514650;font:12px/1.65 Arial,sans-serif}
  .jersey-note{color:#aaa;font:12px Arial,sans-serif}
  .site-footer{margin-top:28px;padding:25px 0;background:var(--ink);color:#eee}
  .footer-inner{width:min(1120px,calc(100% - 38px));margin:auto;display:flex;justify-content:space-between;gap:20px;font:11px/1.6 Arial,sans-serif}
  .footer-inner a{color:var(--pink-soft)}
  .hero-footer{color:#aaa}
  .timeline-key{font:12px/1.6 Arial,sans-serif;color:var(--muted)}
  @media(max-width:760px){.nav-wrap{align-items:flex-start;flex-direction:column;gap:8px;padding:12px 0}.nav-links{width:100%;padding-bottom:2px}.hero-grid{grid-template-columns:1fr}.hero-home{padding-top:48px}.hero-art{max-height:300px;width:auto}.hero-grid h1{font-size:clamp(51px,12vw,80px)}.section-head,.footer-inner{align-items:flex-start;flex-direction:column}.kpis{grid-template-columns:1fr}.kpi{min-height:125px}.callout-grid{grid-template-columns:1fr}}
  @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{transition:none!important}}
</style>
"""

JERSEY_SVG = """
<svg class="hero-art" viewBox="0 0 460 500" role="img" aria-labelledby="jersey-title jersey-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="jersey-title">Stylized pink Inter Miami number 10 jersey</title>
  <desc id="jersey-desc">A custom pink soccer shirt with black trim, a black number 10, and a small star.</desc>
  <defs>
    <linearGradient id="shirt" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#ffd6e5"/><stop offset=".48" stop-color="#ff78ad"/><stop offset="1" stop-color="#f42b82"/></linearGradient>
    <pattern id="stripes" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><rect width="7" height="18" fill="#fff" opacity=".16"/></pattern>
  </defs>
  <path d="M142 61 197 38q33 28 66 0l55 23 85 60-47 77-42-25 5 249H141l5-249-42 25-47-77z" fill="url(#shirt)" stroke="#09090b" stroke-width="8" stroke-linejoin="round"/>
  <path d="M142 61 197 38q33 28 66 0l55 23 85 60-47 77-42-25 5 249H141l5-249-42 25-47-77z" fill="url(#stripes)"/>
  <path d="M197 38q33 34 66 0" fill="none" stroke="#09090b" stroke-width="10"/>
  <path d="m62 121 37 61m299-61-37 61" stroke="#09090b" stroke-width="12"/>
  <path d="M160 238h140" stroke="#09090b" stroke-width="4" opacity=".25"/>
  <text x="231" y="174" text-anchor="middle" fill="#09090b" font-family="Arial,sans-serif" font-size="21" font-weight="900" letter-spacing="3">MIAMI</text>
  <text x="231" y="355" text-anchor="middle" fill="#09090b" font-family="Impact,Arial Narrow,sans-serif" font-size="185" font-weight="900" letter-spacing="-13">10</text>
  <path d="m354 43 7 15 16 2-12 11 3 16-14-8-14 8 3-16-12-11 16-2z" fill="#fff" stroke="#09090b" stroke-width="3"/>
  <text x="230" y="434" text-anchor="middle" fill="#09090b" font-family="Arial,sans-serif" font-size="11" font-weight="900" letter-spacing="3">THE MESSI EFFECT</text>
</svg>
"""


def source_link(key: str) -> str:
    label, url = SOURCES[key]
    return f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>'


def navigation(active: str) -> str:
    items = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{html.escape(label)}</a>'
        for href, label in PAGES
    )
    return f"""<header class="site-header"><div class="nav-wrap">
      <a class="brand" href="index.html">MLS <b>×</b> MESSI <span style="color:#f7b5cd">IMPACT / NO. 10</span></a>
      <nav class="nav-links" aria-label="Main navigation">{items}</nav>
    </div></header>"""


def page(title: str, active: str, body: str) -> str:
    document = f"""<!doctype html>
<html lang="en"><head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="A vivid, source-led look at Lionel Messi's impact on MLS attendance, tickets, jerseys, streaming and global star power.">
  <meta name="theme-color" content="#09090b">
  <title>{html.escape(title)} | Messi x MLS</title>
  {STYLE}
  <script src="https://cdn.plot.ly/plotly-{PLOTLY_JS_VERSION}.min.js"></script>
</head><body>
  {navigation(active)}
  <main>{body}</main>
  <footer class="site-footer"><div class="footer-inner">
    <div>MESSI × MLS · Evidence over hype.<br>Reported outcomes are associations, not proof of cause.</div>
    <div>Sources linked beside each chart. <a href="https://github.com/boloboloaf-hub/mls-messi-growth">Project repository</a></div>
  </div></footer>
  <script>
  document.querySelectorAll(".kpi").forEach(card=>card.addEventListener("click",()=>{{
    const expanded=card.getAttribute("aria-expanded")==="true";
    card.setAttribute("aria-expanded",String(!expanded));
  }}));
  </script>
</body></html>
"""
    return "\n".join(line.rstrip() for line in document.splitlines()) + "\n"


def plot_html(fig: go.Figure, div_id: str) -> str:
    fig.update_layout(
        template="plotly_white",
        autosize=True,
        margin=dict(l=25, r=28, t=100, b=55),
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        font=dict(family="Arial, sans-serif", color=INK, size=12),
        title=dict(font=dict(family="Impact, Arial Narrow, sans-serif", size=22, color=INK), x=0.02, xanchor="left"),
        hoverlabel=dict(bgcolor=INK, font_color=WHITE),
        hovermode="closest",
    )
    return fig.to_html(
        full_html=False,
        include_plotlyjs=False,
        div_id=div_id,
        config={"responsive": True, "displaylogo": False},
    )


def chart_block(fig: go.Figure, div_id: str, source_keys: list[str], note: str) -> str:
    sources = " · ".join(source_link(key) for key in source_keys)
    return f"""<div class="chart-card">{plot_html(fig, div_id)}
      <div class="chart-caption"><span>{html.escape(note)}</span><span>Sources: {sources}</span></div>
    </div>"""


def attendance_figure() -> go.Figure:
    rows = sorted(ATTENDANCE, key=lambda row: row["attendance"])
    fig = go.Figure(go.Bar(
        x=[row["attendance"] for row in rows],
        y=[f'{row["venue"]} · {row["date"]}' for row in rows],
        orientation="h",
        marker=dict(
            color=[PINK_LIGHT if row["source"] != "mls_chicago" else PINK for row in rows],
            line=dict(color=INK, width=1),
        ),
        text=[f'{row["attendance"]:,}' for row in rows],
        textposition="outside",
        customdata=[[row["match"], row["attendance"], row["source"]] for row in rows],
        hovertemplate="%{customdata[0]}<br>%{y}<br>Attendance: %{customdata[1]:,}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Messi road games brought record-size crowds<br><sup>Each bar is a reported attendance at a selected Inter Miami away match.</sup>"),
        showlegend=False,
        height=475,
    )
    fig.update_xaxes(title="Reported match attendance (people)", rangemode="tozero", gridcolor="#f0e5eb")
    fig.update_yaxes(title="Venue and match date", automargin=True, tickfont=dict(size=10))
    return fig


def jersey_figure() -> go.Figure:
    names = [name for name, _ in reversed(JERSEY_RANKS_2023)]
    ranks = [rank for _, rank in reversed(JERSEY_RANKS_2023)]
    colors = [PINK if rank == 1 else PINK_LIGHT for rank in ranks]
    fig = go.Figure(go.Bar(
        x=ranks,
        y=names,
        orientation="h",
        marker=dict(color=colors, line=dict(color=INK, width=1)),
        text=[f"#{rank}" for rank in ranks],
        textposition="outside",
        customdata=ranks,
        hovertemplate="%{y}<br>2023 MLS jersey sales rank: #%{customdata}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Messi topped the 2023 MLS jersey chart<br><sup>Official MLS Store ranking puts the No. 10 first; raw unit sales were not published.</sup>"),
        showlegend=False,
        height=440,
    )
    fig.update_xaxes(title="Rank (lower is better)", range=[10.8, 0], dtick=1, gridcolor="#f0e5eb")
    fig.update_yaxes(title="Player", automargin=True)
    return fig


def signup_figure() -> go.Figure:
    fig = go.Figure(go.Bar(
        x=[row[0] for row in SIGNUPS],
        y=[row[1] for row in SIGNUPS],
        marker=dict(color=[PINK_LIGHT, PINK], line=dict(color=INK, width=1)),
        text=["6,143", "110,000+"],
        textposition="outside",
        customdata=[[row[2]] for row in SIGNUPS],
        hovertemplate="%{x}<br>US MLS Season Pass sign-ups: %{text}<br>%{customdata[0]}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="A one-day streaming sign-up spike<br><sup>US MLS Season Pass sign-ups on debut day versus the day before.</sup>"),
        showlegend=False,
        height=390,
    )
    fig.update_xaxes(title="Date")
    fig.update_yaxes(title="US sign-ups (reported; debut day is a lower bound)", rangemode="tozero", gridcolor="#f0e5eb")
    return fig


def stars_figure() -> go.Figure:
    years = sorted({year for year, _, _ in STAR_ARRIVALS})
    by_year = {
        year: [f"{name} · {club}" for arrival_year, name, club in STAR_ARRIVALS if arrival_year == year]
        for year in years
    }
    fig = go.Figure(go.Bar(
        x=years,
        y=[len(by_year[year]) for year in years],
        marker=dict(color=[PINK_LIGHT, PINK, PINK_LIGHT, PINK], line=dict(color=INK, width=1)),
        text=[str(len(by_year[year])) for year in years],
        textposition="outside",
        textfont=dict(size=12, color=INK),
        customdata=[[by_year[year]] for year in years],
        hovertemplate="First MLS season: %{x}<br>Selected arrivals: %{y}<br>%{customdata[0]}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="A star-studded arrival timeline<br><sup>Illustrative set of internationally renowned players joining MLS after Messi's 2023 arrival.</sup>"),
        showlegend=False,
        height=440,
    )
    fig.update_xaxes(title="First MLS season", dtick=1)
    fig.update_yaxes(title="Players in this selected list", dtick=1, rangemode="tozero", gridcolor="#f0e5eb")
    return fig


def home_body() -> str:
    return f"""
<section class="hero hero-home"><div class="wrap hero-grid">
  <div>
    <div class="eyebrow">One arrival. A whole league feels it.</div>
    <h1>Messi<br><span class="pink">changed</span><br>the game.</h1>
    <p>A bold look at the Messi effect beyond the pitch: the crowds that travelled, the pink shirts fans bought, the streams they started, and the global names that followed.</p>
    <div class="hero-links">
      <a class="button" href="tickets.html">See the crowd →</a>
      <a class="button button-outline" href="fans.html">Follow the fans</a>
    </div>
  </div>
  {JERSEY_SVG}
</div></section>
<div class="wrap">
  <div class="eyebrow">The numbers on the back of the shirt</div>
  <section class="kpis" aria-label="Interactive Messi impact facts">
    <button class="kpi" type="button" aria-expanded="false">
      <span class="kpi-label">Record away crowd</span><span class="kpi-value">75,824</span>
      <span class="kpi-note">Colorado vs. Inter Miami · 2026</span>
      <span class="kpi-detail">MLS reported a club-record crowd for Messi's visit. Source: MLS attendance coverage.</span>
    </button>
    <button class="kpi" type="button" aria-expanded="false">
      <span class="kpi-label">Top-selling MLS shirt</span><span class="kpi-value">#1 · 2023</span>
      <span class="kpi-note">Messi led the official MLS Store ranking</span>
      <span class="kpi-detail">The league published a sales ranking, not item counts. Source: MLS 2023 jersey ranking.</span>
    </button>
    <button class="kpi" type="button" aria-expanded="false">
      <span class="kpi-label">Season Pass sign-ups</span><span class="kpi-value">110K+</span>
      <span class="kpi-note">US sign-ups on Messi debut day</span>
      <span class="kpi-detail">Antenna data reported by Front Office Sports; sign-ups do not equal first-time soccer fans.</span>
    </button>
  </section>
  <section class="section">
    <div class="section-head"><div><div class="eyebrow">Three ways Messi moved MLS</div><h2>Big star. Bigger ripples.</h2></div>
      <p>Every page focuses on a different measurable footprint. Click into a section for interactive charts and source notes.</p>
    </div>
    <div class="callout-grid">
      <article class="callout"><div class="eyebrow">01 · Tickets &amp; attendance</div><h3>Road-game takeover</h3><p>Explore record-breaking crowds at stadiums across the country—and reported ticket-price pressure.</p><a class="button" href="tickets.html">Explore attendance →</a></article>
      <article class="callout"><div class="eyebrow">02 · Jerseys &amp; new fans</div><h3>Pink in the stands</h3><p>See Messi's jersey-sales ranking and the documented MLS Season Pass sign-up bump.</p><a class="button" href="fans.html">Explore fan signals →</a></article>
      <article class="callout"><div class="eyebrow">03 · Global star power</div><h3>The names kept coming</h3><p>Trace selected high-profile international arrivals to MLS from 2023 through 2026.</p><a class="button" href="stars.html">Explore the timeline →</a></article>
      <article class="callout"><div class="eyebrow">A note on the evidence</div><h3>Impact, not magic math</h3><p>These are reported records and sign-ups. They show what happened around Messi's arrival, not proof that one person caused every change.</p></article>
    </div>
  </section>
</div>"""


def tickets_body() -> str:
    return f"""
<div class="wrap">
  <section class="section-hero"><div class="eyebrow">01 · Tickets &amp; stadium attendance</div>
    <h1>The road became <span style="color:#ff2a85">the show.</span></h1>
    <p class="dek">Messi's away dates became destination events. Here are selected, documented crowd milestones—not a complete attendance series.</p>
  </section>
  <section class="section">
    <div class="section-head"><div><div class="eyebrow">Away-day demand</div><h2>When Messi came to town</h2></div>
      <p>Official MLS reports identify club or venue records for these Inter Miami visits. Hover a bar for the matchup and crowd.</p>
    </div>
    {chart_block(attendance_figure(), "messi-attendance-chart", ["mls_chicago", "mls_arrowhead", "mls_new_england", "sold_out_baltimore"], "Selected reported crowds. Baltimore was reported as sold out; other record crowds are not assumed to be sellouts.")}
  </section>
  <div class="callout-grid">
    <article class="callout"><div class="eyebrow">Ticket-price pressure</div><span class="callout-number">1,700%+</span><p>CNBC reported single-game ticket prices surging by more than 1,700% after Messi's move was announced. Secondary-market prices vary by game, date, and listing; this is a reported headline figure, not a league-wide average.</p><p style="margin-top:12px">{source_link("cnbc_ticket_prices")}</p></article>
    <article class="callout"><div class="eyebrow">League-wide backdrop</div><span class="callout-number">11M+</span><p>MLS said regular-season attendance passed 11 million in 2024, surpassing the 2023 mark of 10,900,804. The league cited international stars and matchday experiences among several drivers.</p><p style="margin-top:12px">{source_link("mls_attendance_2024")}</p></article>
  </div>
  <div class="source-note"><strong>How to read this:</strong> “Record crowd” means the source described a club or venue record. It is not automatically equivalent to a sellout. The chart uses selected events highlighted by MLS, not every match Messi played or missed.</div>
</div>"""


def fans_body() -> str:
    jersey = chart_block(
        jersey_figure(),
        "messi-jersey-rank-chart",
        ["mls_jerseys_2023"],
        "MLS ranked adidas jersey retail sales on MLSstore.com through Sept. 12, 2023; quantities were not disclosed.",
    )
    signups = chart_block(
        signup_figure(),
        "season-pass-signups-chart",
        ["fos_subscribers"],
        "Antenna subscription analytics reported by Front Office Sports. The debut-day count is reported as more than 110,000.",
    )
    return f"""
<div class="wrap">
  <section class="section-hero"><div class="eyebrow">02 · Jerseys, streaming &amp; new fans</div>
    <h1>Pink shirt.<br><span style="color:#ff2a85">Global signal.</span></h1>
    <p class="dek">The No. 10 topped MLS jersey sales. Messi's debut also coincided with a historic burst of US sign-ups for MLS Season Pass.</p>
  </section>
  <section class="section">
    <div class="section-head"><div><div class="eyebrow">Merch, ranked</div><h2>The No. 10 led the list</h2></div>
      <p>Official league ranking, not a reconstructed sales estimate. Rank one is the best-selling jersey in the reported list.</p>
    </div>
    {jersey}
  </section>
  <section class="section">
    <div class="section-head"><div><div class="eyebrow">Streaming, measured</div><h2>Debut day = sign-up day</h2></div>
      <p>Sign-ups are observable audience intent. They do not tell us how many subscribers were new to soccer.</p>
    </div>
    {signups}
  </section>
  <div class="callout-grid">
    <article class="callout"><div class="eyebrow">July 2023 · US sign-ups</div><span class="callout-number">288,101</span><p>MLS Season Pass subscribers signed up during July, according to Antenna data reported by Front Office Sports.</p></article>
    <article class="callout"><div class="eyebrow">The previous four months</div><span class="callout-number">241,839</span><p>For comparison, March through June combined recorded fewer sign-ups than July alone. These are service subscriptions, not a count of first-time soccer fans.</p></article>
  </div>
  <div class="source-note"><strong>New fans, carefully:</strong> Public reporting gives subscription and merchandise signals, but not a verified count of people who became new US soccer fans because of Messi. This page does not turn sign-ups into a fan-conversion claim.</div>
</div>"""


def stars_body() -> str:
    return f"""
<div class="wrap">
  <section class="section-hero"><div class="eyebrow">03 · Global star power</div>
    <h1>One icon.<br><span style="color:#ff2a85">More icons.</span></h1>
    <p class="dek">Messi's arrival gave MLS an unmistakable global spotlight. The years that followed brought more internationally renowned players to North American clubs.</p>
  </section>
  <section class="section">
    <div class="section-head"><div><div class="eyebrow">A selected timeline · 2023–2026</div><h2>Big names, new badges</h2></div>
      <p>Hover each year for players and clubs. This is a curated set of high-profile international arrivals, not a complete transfer census.</p>
    </div>
    {chart_block(stars_figure(), "global-star-timeline", ["mls_jerseys_2023", "mls_miami_signings", "mls_world_signings", "mls_giroud", "mls_reus", "mls_2025_arrivals", "mls_2026_signings", "mls_2026_stars"], "Player names and first MLS seasons are illustrative examples drawn from club and MLS coverage; the list is not exhaustive.")}
  </section>
  <div class="callout-grid">
    <article class="callout"><div class="eyebrow">2023–2024 · Miami core</div><h3>Familiar teammates</h3><p>Sergio Busquets and Jordi Alba joined Inter Miami in 2023; Luis Suárez followed for the 2024 season. Their shared Barcelona history made the reunion a global storyline.</p><p style="margin-top:12px">{source_link("mls_miami_signings")}</p></article>
    <article class="callout"><div class="eyebrow">Across the league</div><h3>Stars beyond Miami</h3><p>Olivier Giroud, Marco Reus, Thomas Müller, and Son Heung-min are among the marquee international arrivals shown here; the 2026 intake added further high-profile names.</p><p style="margin-top:12px">{source_link("mls_giroud")} · {source_link("mls_reus")} · {source_link("mls_2025_arrivals")} · {source_link("mls_2026_signings")}</p></article>
  </div>
  <div class="source-note"><strong>Interpretation:</strong> “Following Messi” describes timing, not a proven causal chain. Player recruitment has many drivers, including club ambition, salary rules, sporting projects, and personal choices.</div>
</div>"""


def build_site() -> None:
    DOCS.mkdir(exist_ok=True)
    pages = {
        "index.html": ("The Messi Effect", home_body()),
        "tickets.html": ("Tickets & Attendance", tickets_body()),
        "fans.html": ("Jerseys, Streaming & Fans", fans_body()),
        "stars.html": ("Global Star Power", stars_body()),
    }
    for filename, (title, body) in pages.items():
        (DOCS / filename).write_text(page(title, filename, body), encoding="utf-8")
    for filename in OLD_PAGES:
        old_path = DOCS / filename
        if old_path.is_file():
            old_path.unlink()
    print(f"Built {len(pages)} Messi-impact pages in {DOCS}.")


if __name__ == "__main__":
    build_site()
