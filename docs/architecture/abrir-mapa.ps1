# Abre el mapa como app de escritorio (ventana sin barra de navegador) y cierra el servidor al salir.
$dist = Join-Path $PSScriptRoot 'dist'
if (-not (Test-Path "$dist\index.html")) { Set-Location $PSScriptRoot; npm run build | Out-Null }
$port = 8766
$browser = @(
    "$env:LOCALAPPDATA\Programs\Opera GX\opera.exe",
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) { throw 'No encuentro Opera, Edge ni Chrome.' }
$srv = Start-Process python -ArgumentList '-m', 'http.server', $port, '--directory', $dist -WindowStyle Hidden -PassThru
Start-Sleep 1
# perfil propio: la ventana es un proceso aparte y -Wait espera a que la cierres
Start-Process $browser -ArgumentList "--app=http://localhost:$port/", "--user-data-dir=$env:LOCALAPPDATA\langalpha-map", '--window-size=1500,900' -Wait
Stop-Process -Id $srv.Id -ErrorAction SilentlyContinue
