<#
PowerShell helper to push the current project to a GitHub repo.

Usage (in project root):
  # Run in PowerShell (you may need to activate your venv first, but not required for git)
  .\scripts\push_to_github.ps1 -RemoteUrl "https://github.com/lang-cloud/flappy_bird.git" -Branch "main"

Notes:
- This script will initialize a git repo if one does not exist, add all files, create a commit, set the remote, and attempt to push.
- You must have permission to push to the target repository. If the push is denied, follow the printed instructions to authenticate (use GitHub CLI `gh auth login` or create a personal access token PAT and use it with HTTPS URL).
- This script will not embed credentials into the remote URL automatically.
#>
Param(
    [Parameter(Mandatory=$false)]
    [string]$RemoteUrl = "https://github.com/lang-cloud/flappy_bird.git",
    [Parameter(Mandatory=$false)]
    [string]$Branch = "main",
    [Parameter(Mandatory=$false)]
    [string]$CommitMessage = "Add project files: Flappy Bird"
)

function Write-Ok($msg) { Write-Host $msg -ForegroundColor Green }
function Write-Warn($msg) { Write-Host $msg -ForegroundColor Yellow }
function Write-Err($msg) { Write-Host $msg -ForegroundColor Red }

# Ensure we're running in project root (script path may be in scripts/)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Push-Location $scriptDir\.. | Out-Null

# Check git availability
try {
    Get-Command git -ErrorAction Stop | Out-Null
} catch {
    Write-Err "Git is not installed or not in PATH. Please install Git first: https://git-scm.com/downloads"
    Pop-Location | Out-Null
    exit 1
}

# Initialize git repo if needed
if (-Not (Test-Path .git)) {
    Write-Warn "No .git found — initializing a new git repository..."
    git init
} else {
    Write-Ok ".git directory exists. Using existing repository."
}

# Ensure user.name and user.email are set
$uname = git config user.name
$uemail = git config user.email
if (-Not $uname -or -Not $uemail) {
    Write-Warn "Git user.name or user.email not set. You may be prompted to set them for commits."
}

# Add all files and commit
git add -A
# Only commit if there are changes
$changes = git status --porcelain
if ($changes) {
    git commit -m "$CommitMessage"
    Write-Ok "Committed changes."
} else {
    Write-Warn "No changes to commit."
}

# Configure remote
$existing = git remote get-url origin 2>$null
if ($existing) {
    Write-Warn "Remote 'origin' already exists: $existing"
    if ($existing -ne $RemoteUrl) {
        Write-Warn "Updating remote 'origin' to $RemoteUrl"
        git remote set-url origin $RemoteUrl
    } else {
        Write-Ok "Remote origin already set to the target URL."
    }
} else {
    git remote add origin $RemoteUrl
    Write-Ok "Added remote origin -> $RemoteUrl"
}

# Ensure branch name
try {
    git branch --show-current > $null
} catch {
    # ignore
}

# Create/move to branch
try {
    git checkout -B $Branch
    Write-Ok "Checked out branch '$Branch'"
} catch {
    Write-Err "Failed to checkout branch $Branch"
}

# Push
Write-Host "Attempting to push to $RemoteUrl (branch: $Branch) ..."
try {
    git push -u origin $Branch
    Write-Ok "Push succeeded. Repository should now be available at: $RemoteUrl"
} catch {
    Write-Err "Push failed. Common causes: authentication required or you don't have write access."
    Write-Host "Fallback instructions:" -ForegroundColor Cyan
    Write-Host "  1) Authenticate with GitHub CLI: 'gh auth login' and then 'git push -u origin $Branch'" -ForegroundColor Cyan
    Write-Host "  2) Or create a PAT (with repo scope) and set remote URL to include token temporarily:" -ForegroundColor Cyan
    Write-Host "     git remote set-url origin https://<TOKEN>@github.com/lang-cloud/flappy_bird.git" -ForegroundColor Cyan
    Write-Host "     git push -u origin $Branch" -ForegroundColor Cyan
    Write-Host "  3) Or push using SSH if you have keys: set remote to git@github.com:lang-cloud/flappy_bird.git and push." -ForegroundColor Cyan
    Pop-Location | Out-Null
    exit 1
}

Pop-Location | Out-Null
exit 0

