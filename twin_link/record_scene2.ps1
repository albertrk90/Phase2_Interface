# Onboarding video, scene 2 (8 Dec 2026): the digital twin set up for recording a NOMINAL construction sequence (SIMULATION ONLY).
# Starts only the twin server (127.0.0.1:8080, Remote mode ON) and the Phase 2 trial host (127.0.0.1:8095): no participant app,
# no facilitator consoles, no view renderers. Then prints the recording-view URLs of the two site cameras and opens a preview.
#
#   powershell -ExecutionPolicy Bypass -File twin_link\record_scene2.ps1 [-Size 1920x1080] [-NoPreview]
#
# Recording (OBS): add a Browser source with the URL printed below, width/height = the -Size (default 1920x1080), and turn OFF
# "Shutdown source when not visible". The page renders the site camera itself at that size (the same camera pose and vertical
# field of view as the participant's site view; 16:9 is slightly wider sideways than the 16:10 sensor; -Size 1920x1200 keeps the
# exact sensor framing, then crop or letterbox in the edit). Then drive the robot from a second window:
#   ..\Phase 2_COROL\lab_digital_twin\.venv\Scripts\python.exe docs\onboarding_video\record_sequence.py --arch regolight
#   ... --arch lunar_lantern
# record_sequence.py writes each placement's start and end time (from the moment you press Enter) to media\raw\.
param([string]$Size = "1920x1080", [switch]$NoPreview)
$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$DT = "C:\Users\a1920234\Documents\Phase 2_COROL\lab_digital_twin\digital_twin"
$DTPy = Join-Path (Split-Path -Parent $DT) ".venv\Scripts\python.exe"
$NoQE = Join-Path $Here "console_noquickedit.ps1"

function Wait-Url($url, $seconds) {
    $t0 = Get-Date
    while (((Get-Date) - $t0).TotalSeconds -lt $seconds) {
        try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 1 $url | Out-Null; return $true } catch { Start-Sleep -Milliseconds 300 }
    }
    return $false
}

foreach ($port in 8080, 8095) {
    if (Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue) { throw "port $port is already in use: close the old twin / host first" }
}
Start-Process powershell -ArgumentList "-NoExit", "-Command", "`$host.UI.RawUI.WindowTitle='Twin server (Mohsi, SIMULATION ONLY, 127.0.0.1:8080)'; . '$NoQE'; & '$DTPy' -m uvicorn server:app --host 127.0.0.1 --port 8080" -WorkingDirectory $DT
if (-not (Wait-Url "http://127.0.0.1:8080/api/phase2/objects" 90)) { throw "twin server did not start (see its window)" }
Invoke-RestMethod -Method Post http://127.0.0.1:8080/api/sim/remote -ContentType application/json -Body '{"enabled": true}' | Out-Null
Start-Process powershell -ArgumentList "-NoExit", "-Command", "`$host.UI.RawUI.WindowTitle='Phase 2 trial host (SIMULATION ONLY, 127.0.0.1:8095)'; . '$NoQE'; & '$DTPy' Albert\phase2\trial_host.py" -WorkingDirectory $DT
if (-not (Wait-Url "http://127.0.0.1:8095/api/status" 90)) { throw "trial host did not start (see its window)" }
$st = Invoke-RestMethod http://127.0.0.1:8095/api/status
if (@($st.unresolved | Where-Object { $_ }).Count -gt 0) {
    Write-Host "The trial host is blocked by an earlier request with an unknown outcome: run start_twin_trial.ps1 once to resolve it." -ForegroundColor Yellow
}
$base = "http://127.0.0.1:8080/?config=client_config_phase2_experiment_render.json#p2sidebar=0&p2follow=0&p2record=1&p2size=$Size"
$urlRG = "$base&p2fixedcam=site"
$urlLL = "$base&p2fixedcam=site_lantern"
Write-Host ""
Write-Host "Recording views (OBS Browser source, $Size):" -ForegroundColor Green
Write-Host "  RegoLight site camera:      $urlRG"
Write-Host "  Lunar Lantern site camera:  $urlLL"
Write-Host ""
Write-Host "Robot (second window, from Phase2_Interface):"
Write-Host "  & '$DTPy' docs\onboarding_video\record_sequence.py --arch regolight"
Write-Host "  & '$DTPy' docs\onboarding_video\record_sequence.py --arch lunar_lantern"
if (-not $NoPreview) { Start-Process msedge -ArgumentList "--new-window", "--app=$urlRG" }
