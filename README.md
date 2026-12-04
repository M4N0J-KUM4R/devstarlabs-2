# DevStarLabs website

Static marketing site for DevStarLabs' AWS cloud and DevOps services, AI infrastructure support, and corporate and campus training. Serve the repository root on a static host. No framework or production build is required.

## Preview and edit

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000
```

Open http://localhost:8000. Edit page content and shared structure in `scripts/build.py`, styles in `assets/site.css`, and the enquiry flow in `assets/contact.js`. Commit the regenerated HTML, sitemap and robots file when their sources change.

## Enable public enquiries before launch

Set an approved public business email as `contact_email` or an HTTPS booking page as `booking_url` in `site-config.json`, then regenerate. Leave a field empty if that route is not offered. Until one is set, visitors can prepare and copy a brief, but they cannot contact the business through this site. There is no backend or automatic email delivery. With an email configured, the visitor opens a prefilled draft in their email app and sends it themselves. Test the chosen route end to end before merging.

Set `site_url` to the final canonical HTTPS origin and verify the deployment and redirect on the custom domain. The sitemap excludes legacy topic pages; those URLs stay available with links to the current offer. Do not publish unverified customer numbers, quotes, certifications, support commitments, or prices.
