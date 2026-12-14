"""Generate the profile card from GitHub's contribution calendar and public repos."""
import collections
import html
import datetime
import json
import pathlib
import subprocess

query = """
query {
  user(login:"Dominik-esb") {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false) {
      nodes {
        stargazerCount
        languages(first:100,orderBy:{field:SIZE,direction:DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""
data = json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + query]))
user = data["data"]["user"]
calendar = user["contributionsCollection"]["contributionCalendar"]
days = [d for week in calendar["weeks"] for d in week["contributionDays"]]
current = longest = 0
for day in days:
    if day["contributionCount"]:
        current += 1
        longest = max(current, longest)
    elif day != days[-1]:
        current = 0

repos = user["repositories"]["nodes"]
languages = collections.Counter()
for repo in repos:
    for edge in repo["languages"]["edges"]:
        languages[edge["node"]["name"]] += edge["size"]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="340" viewBox="0 0 1000 340">',
       '<rect width="1000" height="340" rx="14" fill="#0d1622"/>',
       '<path d="M505 32V308" stroke="#293848"/>',
       '<g font-family="Helvetica,Arial,sans-serif">']


def label(x, y, text, size=18, color="#bdcbd9", anchor="start", weight=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{html.escape(str(text))}</text>')


def heading(x, text):
    label(x, 44, text, 23, "#75baff", weight=600)


heading(32, "Contributions")
label(470, 43, f'{calendar["totalContributions"]:,} in 12 months', anchor="end")

# Project the last 18 calendar weeks onto a diamond grid. Draw back to front.
palette = ["#263747", "#136044", "#19985b", "#37c671", "#87eda2"]
cells = []
for week, block in enumerate(calendar["weeks"][-18:]):
    for day in block["contributionDays"]:
        weekday = datetime.date.fromisoformat(day["date"]).isoweekday() % 7
        cells.append((week + weekday, week - weekday, day["contributionCount"]))
for depth, column, count in sorted(cells):
    x, y = 158 + 17 * column, 89 + 6 * depth
    height = min(45, 6 * count.bit_length())
    color = palette[min(4, count.bit_length())]
    svg.append(f'<g transform="translate({x} {y-height})" fill="{color}">')
    if height:
        svg.append(f'<path d="M-16 0l16 5.5 16-5.5v{height}l-16 5.5-16-5.5z" fill="#106443"/>')
        svg.append(f'<path d="M0 5.5l16-5.5v{height}l-16 5.5z" fill="#093e32"/>')
    svg.append('<path d="M0-5.5L16 0 0 5.5-16 0Z"/></g>')

label(32, 259, "Last 18 weeks", 16)
for i, color in enumerate(palette):
    svg.append(f'<rect x="{378+i*19}" y="246" width="14" height="14" rx="3" fill="{color}"/>')

def duration(n):
    return f"{n} day" if n == 1 else f"{n} days"


label(32, 306, f"Current streak  {duration(current)}", 19, "#eef5fc")
label(470, 306, f"12-month best  {duration(longest)}", 19, "#eef5fc", "end")
heading(540, "Most used languages")
total = sum(languages.values())
top = languages.most_common(4)
rest = total - sum(size for _, size in top)
if rest:
    top.append(("Other", rest))
for i, ((name, size), color) in enumerate(zip(top, ["#55c9e6", "#ff9570", "#88d976", "#b39af8", "#8194a8"])):
    y = 86 + i * 36
    label(540, y, name)
    width = 228 * size / total
    for length, fill in [(228, "#243344"), (width, color)]:
        svg.append(f'<rect x="666" y="{y-11}" width="{length:.2f}" height="10" rx="5" fill="{fill}"/>')
    label(968, y, f"{size / total:.1%}", anchor="end")
label(540, 259, "By code size · public repos excluding forks", 16)
label(540, 306, f"{len(repos)} repositories", 19, "#eef5fc")
stars = sum(repo["stargazerCount"] for repo in repos)
label(968, 306, f"★  {stars} stars", 19, "#eef5fc", "end")
svg.append('</g></svg>')
pathlib.Path("activity.svg").write_text("\n".join(svg)+"\n")
