import os
from pathlib import Path
from github_api import fetch_contributions
from themes.web import generate_web_svg

THEMES = {
    "web": generate_web_svg,
}


def main():
    username = os.environ.get("GITHUB_USER")
    token = os.environ.get("GITHUB_TOKEN")
    theme = os.environ.get("THEME", "web").lower()
    output_path = os.environ.get("OUTPUT_PATH", "dist/hero-contrib.svg")

    if not username or not token:
        raise ValueError("GITHUB_USER und GITHUB_TOKEN müssen als Umgebungsvariablen gesetzt sein.")

    if theme not in THEMES:
        raise ValueError(f"Unbekanntes Theme '{theme}'. Verfügbar: {', '.join(THEMES.keys())}")

    print(f"Lade Contributions für '{username}'...")
    data = fetch_contributions(username, token)

    print(f"Generiere SVG mit Theme '{theme}'...")
    svg_content = THEMES[theme](data)

    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(svg_content, encoding="utf-8")
    print(f"Fertig! Gespeichert unter: {out_file}")


if __name__ == "__main__":
    main()