# Trae lo nuevo de upstream, lo fusiona en la rama actual, regenera el mapa y avisa.
Set-Location (Split-Path $PSScriptRoot)
function Notify($msg) {
    Add-Type -AssemblyName System.Windows.Forms, System.Drawing
    $n = New-Object System.Windows.Forms.NotifyIcon -Property @{ Icon = [System.Drawing.SystemIcons]::Information; Visible = $true }
    $n.ShowBalloonTip(10000, 'LangAlpha', $msg, 'Info'); Start-Sleep 12; $n.Dispose()
}
$old = git rev-parse upstream/main
git fetch -q upstream main:main 2>&1 | Out-Null
git fetch -q upstream main
$new = git rev-parse upstream/main
if ($old -eq $new) { exit 0 }
$count = git rev-list --count "$old..$new"
$subjects = (git log --format='- %s' -n 5 "$old..$new") -join "`n"
if (git status --porcelain) { Notify "$count commits nuevos en upstream. No fusionado: hay cambios sin commit."; exit 1 }
git merge --no-edit upstream/main 2>&1 | Out-Null
if ($LASTEXITCODE) { git merge --abort; Notify "$count commits nuevos en upstream, pero hay conflicto: fusiona a mano."; exit 1 }
python docs/stack-map/build.py 2>&1 | Out-Null
Notify "Actualizado: $count commits nuevos.`n$subjects"
