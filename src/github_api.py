import os
import requests

GITHUB_GRAPHQL_URL = "https://api.github.com/graphql"

QUERY = """
query($userName: String!) {
  user(login: $userName) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            contributionLevel
            date
            weekday
          }
        }
      }
    }
  }
}
"""

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_contributions(username: str, token: str) -> dict:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    response = requests.post(
        GITHUB_GRAPHQL_URL,
        json={"query": QUERY, "variables": {"userName": username}},
        headers=headers,
        timeout=15,
    )
    response.raise_for_status()
    data = response.json()

    if "errors" in data:
        raise RuntimeError(f"GitHub API Fehler: {data['errors']}")

    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]

    # Level-Strings direkt in 0-4 umwandeln, damit die Themes leichter damit arbeiten können
    weeks = []
    for week in calendar["weeks"]:
        days = []
        for day in week["contributionDays"]:
            days.append({
                "date": day["date"],
                "count": day["contributionCount"],
                "level": LEVEL_MAP.get(day["contributionLevel"], 0),
                "weekday": day["weekday"],
            })
        weeks.append(days)

    return {
        "total": calendar["totalContributions"],
        "weeks": weeks,
    }