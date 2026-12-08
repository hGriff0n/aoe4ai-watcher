# Prints the path to the AoE4 Content Editor's EssenceLauncher.exe, searching every Steam library.
# Exits 1 if it isn't found.
$rel = 'steamapps\common\Age of Empires IV Content Editor\EssenceLauncher.exe'
$steam = (Get-ItemProperty 'HKCU:\Software\Valve\Steam' -ErrorAction SilentlyContinue).SteamPath
if (-not $steam) { Write-Error 'Steam is not installed'; exit 1 }
$libs = @($steam) + (Select-String -Path "$steam\steamapps\libraryfolders.vdf" -Pattern '"path"\s+"(.+)"' -ErrorAction SilentlyContinue |
    ForEach-Object { $_.Matches[0].Groups[1].Value -replace '\\\\', '\' })
$found = $libs | ForEach-Object { Join-Path $_ $rel } | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $found) { Write-Error 'EssenceLauncher.exe not found in any Steam library'; exit 1 }
$found
