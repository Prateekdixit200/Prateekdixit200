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
- The HTML picture elements switch artwork based on the viewer's light/dark preference. SVG animations include a flowing data packet, sequential workflow signals, animated project icons, toolkit waveforms and a footer cursor. Support may depend on GitHub and browser handling; reduced-motion preferences are respected.
- No unconfirmed email address or resume URL is publicized. Add them to the navigation after verifying your preferred contact details.
- No profile view count is included; a third-party tracker is optional.

## Notes

Project descriptions and repository URLs were checked against the public project READMEs. The portfolio URL was supplied by Prateek. The profile has six selected projects and links to the live portfolio.
