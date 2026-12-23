#!/bin/sh
# Runs on Netlify for each deploy.
# Puts the site's real address into canonical links, the sitemap and share previews,
# and hides the site from search engines while it is still on a netlify.app address.
set -eu
SITE="${URL:?Netlify sets URL}"
SITE="https://${SITE#*://}"
SITE="${SITE%/}"
find public -type f \( -name '*.html' -o -name '*.xml' -o -name 'robots.txt' \) \
  -exec sed -i "s|https://www\.kennesaw-defense\.com|$SITE|g" {} +
case "$SITE" in
  *.netlify.app) printf '/*\n  X-Robots-Tag: noindex\n' > public/_headers; echo "Hidden from search engines: $SITE" ;;
  *) echo "Open to search engines: $SITE" ;;
esac
