param($ch)
$v=New-Object -ComObject SAPI.SpVoice
$t=New-Object -ComObject SAPI.SpObjectToken
$t.SetId('HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices\Tokens\MSTTS_V110_viVN_An')
$v.Voice=$t
$v.Rate=1
$i=0
foreach($line in (Get-Content -Encoding utf8 "$ch.txt")){
$a=$line.Split('|')
if($a.Count -eq 3){
$s=New-Object -ComObject SAPI.SpFileStream
$s.Open("$pwd\$ch-$i.wav",3)
$v.AudioOutputStream=$s
[void]$v.Speak($a[2])
$s.Close()
$i++
}}
Write-Output $i
