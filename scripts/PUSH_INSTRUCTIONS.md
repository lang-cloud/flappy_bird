Push instructions — How to upload this project to the GitHub repo

Target repo: https://github.com/lang-cloud/flappy_bird.git

Prerequisites
- Git installed and available in PATH
- You have write access to the target repository (or you will authenticate with a PAT or gh)
- Optionally: GitHub CLI (`gh`) for easier authentication: https://cli.github.com/

One-line recommended flow (PowerShell, run in project root):

```powershell
cd 'C:\Users\ASUS\PycharmProjects\PythonProject'
# (optional) activate venv
. .\.venv\Scripts\Activate.ps1
# Run helper script (will init repo, commit, set remote, push)
.\scripts\push_to_github.ps1 -RemoteUrl 'https://github.com/lang-cloud/flappy_bird.git' -Branch 'main' -CommitMessage 'Initial commit: Flappy Bird project files'
```

If push fails due to authentication, try one of the following:

1) Use GitHub CLI:
```powershell
gh auth login
# then re-run push script
.\scripts\push_to_github.ps1 -RemoteUrl 'https://github.com/lang-cloud/flappy_bird.git' -Branch 'main'
```

2) Use a Personal Access Token (PAT) with repo scope (not recommended to embed in URL permanently):
```powershell
# Replace <TOKEN> with your PAT (keep it secret). This sets remote URL temporarily for push.
git remote set-url origin https://<TOKEN>@github.com/lang-cloud/flappy_bird.git
git push -u origin main
# Optionally restore remote to HTTPS without token after push:
git remote set-url origin https://github.com/lang-cloud/flappy_bird.git
```

3) Use SSH (preferred if you have SSH keys configured):
```powershell
git remote set-url origin git@github.com:lang-cloud/flappy_bird.git
git push -u origin main
```

If you do not have permission to push to the target repo, you can also fork the repo on GitHub and push to your fork, then open a pull request to the upstream repo.

If you want, paste the output of the helper script here and I will help interpret and resolve any errors.

