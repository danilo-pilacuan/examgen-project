$ErrorActionPreference = "Continue"
$dir = "escrito\assets\Tesis_MVP_v1\figures_svg"
$mmdFiles = Get-ChildItem "$dir\g*.mmd"
Write-Output "Rendering $($mmdFiles.Count) diagrams to SVG..."
foreach ($f in $mmdFiles) {
    $base = [System.IO.Path]::GetFileNameWithoutExtension($f.Name)
    & npx mmdc -i $f.FullName -o "$dir\$base.svg" -b white -p puppeteer-config.json 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) { Write-Output "OK svg: $base" } else { Write-Output "FAIL svg: $base" }
}
