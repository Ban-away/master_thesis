$log = Get-Content -LiteralPath "D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.log" -Raw
$of = [regex]::Matches($log, "Overfull \\hbox \((\d+\.\d+)pt too wide\)")
Write-Output ("OVERFULL_COUNT=" + $of.Count)
$vals = $of | ForEach-Object { [double]$_.Groups[1].Value }
if ($vals) {
    Write-Output ("MAX=" + ($vals | Measure-Object -Maximum).Maximum)
    Write-Output ("GT3=" + ($vals | Where-Object { $_ -gt 3 }).Count)
    $vals | Where-Object { $_ -gt 3 } | ForEach-Object { Write-Output ("  " + $_) }
} else { Write-Output "no overfull" }
