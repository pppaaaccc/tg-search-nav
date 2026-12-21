#!/usr/bin/env bash
set -euo pipefail

cd /home/ee/tg-search-nav
python3 scripts/build_articles.py --publish-next

if ! git diff --quiet || [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "chore: weekly SEO article publish and sitemap refresh ($(date +%F))"
  git push origin main
  echo "Weekly update pushed to GitHub -> Cloudflare Pages auto-deploy triggered."
else
  echo "No changes to push."
fi
