# Install your GitHub profile README

This is a standalone profile repository, not your existing portfolio application's repository.

1. Sign into GitHub and visit https://github.com/new.
2. Set the owner to **Prateekdixit200**, repository name to **Prateekdixit200** and visibility to **Public**. Only a public repository matching your username can display a profile README. Do not use the portfolio repo.
3. Create the repository. If you choose to initialize with a README, replace that starter README with the supplied file.
4. Upload the file `README.md`, and the complete `assets/` folder to the repository root. Keep all filenames and paths unchanged. Also upload `profile.json`, `scripts/render.py`, and optionally this setup guide for easy edits later.
5. Commit to the default branch. Visit https://github.com/Prateekdixit200 to see your profile README.

## Git commands (optional)

If you make an empty repository, open a terminal in the extracted folder and run:

```bash
git init -b main
git add README.md assets/ profile.json scripts/ SETUP.md
git commit -m "Create Prateek.OS profile README"
git remote add origin https://github.com/Prateekdixit200/Prateekdixit200.git
git push -u origin main
```

If you initialize the remote with a starter README, clone it first and copy these files into the clone instead of running `git init`.

## Customization

- Edit `profile.json` to change your name, featured work, links, skills, or professional background.
- Run `python scripts/render.py` (or `python3 scripts/render.py`) from the repository root to regenerate the SVGs and README.
- No Python packages, external image servers, personal tokens or GitHub Actions are required.
- The HTML picture elements switch artwork based on the viewer's light/dark preference. Subtle SVG animation may depend on GitHub/browser handling; static artwork remains readable.
- No unconfirmed email address or resume URL is publicized. Add them to the navigation after verifying your preferred contact details.
- No profile view count is included: the reference uses a third-party tracker, which you can choose to add separately if desired.

## Notes

The design is original and uses a systems-oriented graphic language rather than a clone of the inspiration. Project descriptions and repository URLs were checked against the public project READMEs. The portfolio URL was supplied by Prateek. The profile has six selected projects and links to the live portfolio.
