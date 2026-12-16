# Lists the remote methods a running AoE4 exposes over its dev RPC channel, using the
# client the Content Editor ships with (Essence.Rpc.ObjectModel.HookChannel).
# Start the game first with: RelicCardinal.exe -dev -enableRpc (offline).
# Run in Windows PowerShell 5.1 (the client DLLs target .NET Framework 4.7.2).
param(
    [string]$GamePath = 'C:\Program Files (x86)\Steam\steamapps\common\Age of Empires IV',
    [int]$TimeoutSeconds = 10
)

foreach ($dll in 'GamesTest.Rpc.Client', 'Essence.Core', 'EngineObjectModel') {
    Add-Type -Path (Join-Path $GamePath "$dll.dll")
}

$proc = Get-Process RelicCardinal -ErrorAction Stop
$ports = Get-NetTCPConnection -State Listen -OwningProcess $proc.Id | Select-Object -ExpandProperty LocalPort -Unique

$out = Join-Path $PSScriptRoot '..\data\rpc_methods.txt'
New-Item -ItemType Directory -Force (Split-Path $out) | Out-Null

& {
    "probe $(Get-Date -Format o), pid $($proc.Id), listening ports: $($ports -join ', ')"
    foreach ($port in $ports) {
        $ch = $null
        try {
            $ch = [Essence.Rpc.ObjectModel.HookChannel]::new([Net.IPAddress]::Loopback, $port)
            $ch.Connect([TimeSpan]::FromSeconds($TimeoutSeconds))
            $names = @($ch.GetRemoteMethods() | ForEach-Object Name | Sort-Object)
            "port ${port}: connected, $($names.Count) remote methods"
            $names | ForEach-Object { "  $_" }
        } catch {
            "port ${port}: $($_.Exception.GetBaseException().GetType().Name): $($_.Exception.GetBaseException().Message)"
        } finally {
            if ($ch) { try { $ch.Dispose() } catch {} }
        }
    }
} | Tee-Object -Variable lines
$lines | Set-Content -Encoding utf8 $out

"saved to $out"
