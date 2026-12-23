# Kennesaw Defense Academy website

A plain HTML site, hosted on Netlify from the `public` folder.

- **Front page:** `public/index.html`. Look: `public/style.css`. Course arrows and request form: `public/site.js`.
- **Course pages:** edit `tools/courses.json`, then run `python3 tools/build.py`. It writes the pages, the sitemap and the forwards from the old Wix addresses. Change prices on the front page too; the script stops if they differ.
- **Requests:** the form uses Netlify Forms, under the name `training-request`. Form detection must be on, and an email notification must be set in Netlify. Netlify only finds the form on deploys made after form detection was turned on.
- **Search engines:** the site stays hidden while it is on a `netlify.app` address. Once the real domain is the primary domain in Netlify, the next deploy opens it to search engines by itself.
- **Preview address:** https://kennesaw-defense-academy.netlify.app. Every push to `main` updates it and uses some of the plan's credits, so group small changes into one push.
