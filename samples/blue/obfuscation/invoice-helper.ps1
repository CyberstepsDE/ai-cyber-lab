# Invoice helper v1.3 (training sample, Cybersteps AI Cyber Lab: harmless, prints a flag)
$a = @('==AAnAQfAQGAuBANAgGAfBQe','AIGAfBAZAMDA0BANAMGAzBQd','AYGAiBAMAMDAkBweAMFAQBQR','AQFATBgUAUEACBQWAMEAnAAI','AQHAzBwbAgEAtAQZAQHApBgc','AcFAgAwOAcCAuAQZAQHAlBAb','AAHAtBwbAMGAgAwaAMGAlBAa','AMGAgAQZAMGApBwbAYHAuBQS','AcCAgAAdAMHAvBASA0CAlBAd','AkGAyBwV')
$b = ($a -join '')
$c = -join ($b.ToCharArray() | ForEach-Object { $_ })[($b.Length-1)..0]
$d = [System.Text.Encoding]::Unicode.GetString([System.Convert]::FromBase64String($c))
$e = [char[]](73,69,88) -join ''
& (Get-Alias $e) $d
