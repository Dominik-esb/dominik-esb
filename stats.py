"""Generate the profile card from GitHub's contribution calendar and public repos."""
import collections
import html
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
        languages(first:10,orderBy:{field:SIZE,direction:DESC}) {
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
stats = [(calendar["totalContributions"], "Contributions"), (current, "Streak · days"),
         (longest, "Best · days"), (sum(r["stargazerCount"] for r in repos), "Stars earned")]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="232" viewBox="0 0 1000 232">',
       '<rect width="1000" height="232" rx="14" fill="#0b192c"/>',
       '<g font-family="Helvetica,Arial,sans-serif" fill="#f1f7f5">']
for i, (value, label) in enumerate(stats):
    x = 132 + 245*i
    svg.append(f'<text x="{x}" y="61" text-anchor="middle" font-size="38" font-weight="700">{value}</text>')
    svg.append(f'<text x="{x}" y="93" text-anchor="middle" font-size="20" fill="#92d9cf">{label}</text>')
top = languages.most_common(4)
rest = sum(languages.values()) - sum(size for _, size in top)
if rest:
    top.append(("Other", rest))
x = 40
for i, ((name, size), color) in enumerate(zip(top, ["#65d5c0","#ffb175","#92baff","#da9ee3","#bbc8d5"])):
    proportion = size / sum(languages.values())
    width = 920 * proportion
    svg.append(f'<rect x="{x:.2f}" y="124" width="{width:.2f}" height="9" fill="{color}"/>')
    x += width
    svg.append(f'<text x="{40+i*188}" y="168" font-size="18" fill="{color}">{html.escape(name)} {proportion:.1%}</text>')
svg.append(f'<text x="40" y="207" font-size="16" fill="#a5bbcb">Past year of activity · Stars and languages across public, non-fork repos · {days[-1]["date"]}</text>')
svg.append('</g></svg>')
pathlib.Path("stats.svg").write_text("\n".join(svg)+"\n")
