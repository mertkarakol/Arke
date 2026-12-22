<#
.SYNOPSIS
    Updates an existing local Arke binary in place without uninstalling or touching settings.
.DESCRIPTION
    Replaces target arke.exe with the downloaded build from the same folder,
    verifies SHA-256 if arke.exe.sha256 is present, keeps a .bak backup of the previous binary,
    and optionally relaunches Arke. All user settings/tabs/workspaces in %APPDATA%\Arke are preserved.
.EXAMPLE
    .\update-local.ps1 -InstallDir "$env:LOCALAPPDATA\Arke" -Relaunch
#>
[CmdletBinding()]
param(
    [string]$InstallDir = "$env:LOCALAPPDATA\Arke",
    [switch]$Relaunch
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$newExe = Join-Path $scriptDir "arke.exe"
$shaFile = Join-Path $scriptDir "arke.exe.sha256"

if (-not (Test-Path $newExe)) {
    throw "New binary not found: $newExe"
}

if (Test-Path $shaFile) {
    $expected = ((Get-Content $shaFile -Raw).Trim() -split "\s+")[0].ToLower()
    $actual = (Get-FileHash $newExe -Algorithm SHA256).Hash.ToLower()
    if ($expected -ne $actual) {
        throw "SHA-256 mismatch! Expected $expected, got $actual."
    }
    Write-Host "SHA-256 verified: $actual" -ForegroundColor Green
}

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
$targetExe = Join-Path $InstallDir "arke.exe"
$backupExe = "$targetExe.bak"

# Close any running instance so the executable is unlocked for replacement.
$running = Get-Process -Name "arke" -ErrorAction SilentlyContinue
if ($running) {
    Write-Host "Stopping running Arke process(es)..." -ForegroundColor Yellow
    $running | Stop-Process -Force
    Start-Sleep -Milliseconds 600
}

if (Test-Path $targetExe) {
    Copy-Item $targetExe $backupExe -Force
    Write-Host "Backed up previous binary to: $backupExe"
}

Copy-Item $newExe $targetExe -Force
# Remove Mark of the Web (Zone.Identifier) copied from the downloaded zip so SmartScreen doesn't warn on first launch.
Unblock-File -Path $targetExe -ErrorAction SilentlyContinue
Write-Host "Updated successfully in place: $targetExe" -ForegroundColor Green
Write-Host "Settings, tabs, and workspaces under %APPDATA%\Arke were left untouched."

if ($Relaunch) {
    Start-Process -FilePath $targetExe -WorkingDirectory $InstallDir
}
