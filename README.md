# 🕸️ Hero Contribution Graph

A customizable GitHub Action that turns your contribution grid into animated, comic- and sci-fi-inspired SVG art.

## ✨ Themes

| Theme | Status | Description |
| :--- | :--- | :--- |
| `web` | ✅ Ready | Dark crimson grid with animated spider webs & a swinging hero |
| `infinity` | 🚧 Coming Soon | Cosmic color palette with snap animation |
| `hud` | 🚧 Coming Soon | Sci-fi laser scan interface |

## 🚀 Usage

### 1. Add the Workflow
Create `.github/workflows/hero-contrib.yml` in your profile repository (`<username>/<username>`):

```yaml
name: Generate Hero Contribution Graph

on:
  schedule:
    - cron: '0 0 * * *'
  workflow_dispatch:
  push:
    branches:
      - main

jobs:
  generate:
    permissions:
      contents: write
    runs-on: ubuntu-latest

    steps:
      - name: Generate Hero SVG
        uses: Exoshiva/hero-contribution-graph@main
        with:
          github_user_name: ${{ github.repository_owner }}
          github_token: ${{ secrets.GITHUB_TOKEN }}
          theme: 'web'
          output_path: 'dist/hero-contrib.svg'

      - name: Push SVG to output branch
        uses: crazy-max/ghaction-github-pages@v3.1.0
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}