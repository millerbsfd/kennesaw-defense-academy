# Kennesaw Defense Academy website

A plain HTML site, no build step. `index.html` holds the text, courses and prices; `style.css` the look; `site.js` the course arrows and request form.

- **Hosting:** Netlify publishes the repository root. Settings are in `netlify.toml`.
- **Requests:** the form uses Netlify Forms, under the name `training-request`. Form detection must be on, and an email notification must be set in Netlify.
- **Launch day:** remove the `X-Robots-Tag` line in `netlify.toml` so search engines can list the site.
