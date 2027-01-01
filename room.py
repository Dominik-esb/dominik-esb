"""Render the Hamburg profile room with python3 room.py > preview.svg."""
import datetime
import html
import json
import pathlib
import re
import string
import subprocess
import sys
import textwrap
import unicodedata
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).parent
PROFILE = "Dominik-esb/dominik-esb"
WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast?latitude=53.5413&longitude=9.9841"
    "&current=temperature_2m,weather_code,is_day&timezone=Europe%2FBerlin"
)
COMMITS_URL = (
    "https://api.github.com/search/commits?q=author%3ADominik-esb+is%3Apublic"
    "+-repo%3ADominik-esb%2Fdominik-esb&sort=committer-date&order=desc&per_page=20"
)


def fetch(url):
    return json.loads(subprocess.check_output([
        "curl", "--fail", "--silent", "--show-error", "--retry", "3",
        "--max-time", "20", url,
    ]))


def condition(code):
    # WMO codes returned by Open-Meteo. Keep labels short for the clock display.
    for codes, label in [
        ((0, 1), "Clear"), ((2,), "Cloudy"), ((3,), "Overcast"),
        ((45, 48), "Fog"), ((51, 53, 55, 56, 57), "Drizzle"),
        ((61, 63, 65, 66, 67), "Rain"), ((80, 81, 82), "Showers"),
        ((71, 73, 75, 77, 85, 86), "Snow"), ((95, 96, 97, 99), "Storm"),
    ]:
        if code in codes:
            return label
    raise ValueError(f"Unknown weather code {code}")


def window(current, stamp):
    # stamp is the render time. The weather sample's own time is rounded down
    # to a quarter hour, so it would set the clock up to 15 minutes slow.
    day = current["is_day"]
    code = current["weather_code"]
    label = condition(code)
    fair = code in (0, 1, 2)
    if day:
        sky = ("#459ceb", "#a9e3ed", "#ffe4a0") if fair else ("#456388", "#89a7bc", "#d0d5d9")
        water, glass, light = "#246988", "#88e1dc", "#c5e8ed"
    else:
        sky = ("#101939", "#283f84", "#cc7882") if fair else ("#111a38", "#2c4971", "#6f829e")
        water, glass, light = "#122e50", "#50b2b7", "#ffd389"

    sky_art = []
    weather = []
    if fair:
        if not day:
            sky_art.append('<use href="#stars"/>')
        sky_art.append('<use href="#sun"/>' if day else '<use href="#moon"/>')
    if code != 0:
        sky_art.append(f'<g class="drift" opacity="{.54 if day else .28}"><use href="#clouds"/></g>')
        if not fair:
            sky_art.append('<use href="#clouds" transform="translate(-65 34)" opacity=".22"/>')
    if label == "Fog":
        weather.append('<rect width="336" height="236" fill="url(#fog)"/>')
    if label == "Snow":
        weather.append('<g class="snow"><rect x="-32" y="-80" width="400" height="330" fill="url(#flakes)"/></g>')
    if label in ("Rain", "Drizzle", "Storm", "Showers"):
        weather.append(f'<g class="rain" opacity="{.32 if label == "Drizzle" else .62}">'
                       '<rect y="-80" width="400" height="330" fill="url(#drops)"/></g>')
    if label == "Storm":
        sky_art.append('<path class="bolt" opacity="0" fill="#fffada" d="M259 0h24l-36 45h20l-54 57 25-48h-17z"/>')
    return dict(
        sky_top=sky[0], sky_mid=sky[1], horizon=sky[2], glass=glass, light=light, water=water,
        sky_art="".join(sky_art), precipitation="".join(weather),
        minute=stamp.minute * 6, hour=(stamp.hour % 12) * 30 + stamp.minute / 2,
        temperature=round(current["temperature_2m"]), condition=label,
        time=stamp.strftime("%H:%M"), date=stamp.strftime("%d %b %Y"),
    )


def clean(text):
    # Reject invisible controls (including bidi overrides) and escape XML.
    return html.escape("".join(c for c in text if not unicodedata.category(c).startswith("C")))


def public_commits(items):
    seen = set()
    for item in items:
        repo = item["repository"]
        sha = item["sha"]
        if (repo["private"] or repo["full_name"].lower() == PROFILE.lower()
                or sha in seen or (item.get("author") or {}).get("login", "").lower() != "dominik-esb"):
            continue
        seen.add(sha)
        subject = item["commit"]["message"].partition("\n")[0].strip() or "(no subject)"
        pr = re.search(r" \((#\d+)\)$", subject)
        yield (sha[:7], repo["name"], pr[1] if pr else "", subject[:pr.start()] if pr else subject)
        if len(seen) == 8:
            break


def terminal(items):
    commits = list(public_commits(items))
    if not commits:
        raise ValueError("No public commits returned. Keep the last good room.")
    rows = []
    frames = []
    # Repeat the first two visible rows so the last scroll lands on frame zero.
    count = len(commits)
    if count > 2:
        commits.extend(commits[:2])
    for i, (sha, repo, pr, title) in enumerate(commits):
        y = 204 + 66 * i
        name = repo if len(repo) <= 21 else repo[:20] + "…"
        rows.append(f'<text x="432" y="{y}" fill="#ffbf7f">{clean(sha)}'
                    f'<tspan x="516" fill="#70dece">{clean(name)}</tspan>'
                    f'<tspan x="832" fill="#95adcc" text-anchor="end">{clean(pr)}</tspan></text>')
        for j, line in enumerate(textwrap.wrap(title, width=40, max_lines=2, placeholder="…")):
            rows.append(f'<text x="432" y="{y+21+19*j}" fill="#e1ecfd">{clean(line)}</text>')
    if count > 2:
        for i in range(count):
            frames.append(f'{100*i/count:g}%,{100*(i+.83)/count:g}%{{transform:translateY({-66*i}px)}}')
        frames.append(f'100%{{transform:translateY({-66*count}px)}}')
    return dict(rows="\n".join(rows), scroll="\n".join(frames), seconds=4 * count)


def render(current, items, now):
    template = string.Template((ROOT / "room.svg.in").read_text(encoding="utf-8"))
    svg = template.substitute(**window(current, now), **terminal(items))
    ET.fromstring(svg)
    return svg


if __name__ == "__main__":
    weather = fetch(WEATHER_URL)
    # Open-Meteo reports Hamburg's UTC offset, so no time zone database is needed.
    hamburg = datetime.timezone(datetime.timedelta(seconds=weather["utc_offset_seconds"]))
    result = render(weather["current"], fetch(COMMITS_URL)["items"], datetime.datetime.now(hamburg))
    sys.stdout.write(result)
