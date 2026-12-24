# Safe Netlify migration (do not replace production first)

The existing production Git repository and Netlify site stay unchanged until the new site passes review.

1. Back up the current GitHub main branch, including its commit history. Use `git clone https://github.com/xiaoleiren/xiaolei.ren.git` on your computer, and create an independent migration branch:
   `git switch -c redesign-al-folio`.
2. Replace the migration branch's Hugo files with the contents of this package, **including hidden directories**. Keep the original repository's .git directory. Do not leave old `public/`, Hugo configuration, old GitHub workflows, or Hugo build-related files in the replacement tree.
3. Commit and push only the new branch, not main. Create a pull request; review the GitHub verification workflow and use Netlify Deploy Preview. Enable Deploy Previews if disabled. Do not change the production branch or DNS.
4. Netlify settings from the supplied netlify.toml:
   - Build command: `bash scripts/build.sh`
   - Publish directory: `_site`
   - Base directory: repository root
   - Ruby: 3.3.5; Node: 22; JEKYLL_ENV: production
   - Production domain: xiaolei.ren; baseurl empty
   - Confirm no Hugo-specific cache plugin is still configured in the Netlify UI.
5. Verify desktop and mobile presentation, links, courses, publication records, portraits, dark mode, and absence of demo content on the preview URL. Ensure the build and `verify_built_site.py` pass before merging.
6. Once satisfied, merge the redesign pull request into main. Existing Netlify production site should rebuild. Verify HTTPS and all key routes on xiaolei.ren. If anything breaks, redeploy the last successful production deployment or revert the merge.

Do not change domain registration or DNS; the hostname remains as-is.

**Dependency note:** local production build needs network access to RubyGems and the pinned Git source in Gemfile.lock. In the current execution environment Ruby/Jekyll were unavailable. A green Netlify Deploy Preview is therefore a mandatory remaining acceptance gate.
