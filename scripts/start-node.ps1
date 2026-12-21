[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+$')][string]$Repo,
    [ValidateRange(16,256)][int]$Workers = 32,
    [switch]$Once
)
$ErrorActionPreference = "Stop"
foreach ($app in "python", "gh", "ffmpeg") {
    Get-Command -Name $app -CommandType Application -ErrorAction Stop | Out-Null
}
$oldRepo = $env:REGION_REPO
$oldToken = $env:REGION_TOKEN
try {
    $env:REGION_REPO = $Repo
    if (-not $env:REGION_TOKEN) {
        $secret = Read-Host "Private relay token" -AsSecureString
        $env:REGION_TOKEN = [System.Net.NetworkCredential]::new("", $secret).Password
    }
    $nodeArgs = @("-B", "-X", "utf8", (Join-Path $PSScriptRoot "regional.py"), "node", "--workers", $Workers)
    if ($Once) { $nodeArgs += "--once" }
    & python @nodeArgs
    if ($LASTEXITCODE -ne 0) { throw "Regional node exited with code $LASTEXITCODE" }
} finally {
    $env:REGION_TOKEN = $oldToken
    $env:REGION_REPO = $oldRepo
}
