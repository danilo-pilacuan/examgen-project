$ErrorActionPreference = "Continue"
$dir = "escrito\assets\Tesis_MVP_v1\figures_svg"
$mmdFiles = Get-ChildItem "$dir\g*.mmd"
Write-Output "Rendering $($mmdFiles.Count) diagrams to high-res PNG via mmdc..."
foreach ($f in $mmdFiles) {
    $base = [System.IO.Path]::GetFileNameWithoutExtension($f.Name)
    & npx mmdc -i $f.FullName -o "$dir\$base.png" -b white -s 4 -p "$dir\puppeteer-config.json" *> "$dir\$base.png.log"
    if (Test-Path "$dir\$base.png") { Write-Output "OK png: $base" } else { Write-Output "FAIL png: $base" }
}
