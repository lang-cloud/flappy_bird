# Download OpenSans-Regular.ttf into assets folder if not exists
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$assets = Join-Path $scriptDir '..\assets'
$dest = Join-Path $assets 'OpenSans-Regular.ttf'
if (-Not (Test-Path $assets)) { New-Item -ItemType Directory -Path $assets | Out-Null }
if (Test-Path $dest) { Write-Host "Font already exists: $dest"; exit 0 }

$fontUrl = 'https://github.com/google/fonts/raw/main/apache/opensans/OpenSans-Regular.ttf'
try {
    Write-Host "Downloading OpenSans-Regular.ttf..."
    Invoke-WebRequest -Uri $fontUrl -OutFile $dest -UseBasicParsing -ErrorAction Stop
    Write-Host "Downloaded font to: $dest"
} catch {
    Write-Error "Failed to download font: $_"
    exit 1
}
