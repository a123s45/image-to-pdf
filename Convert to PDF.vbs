' Convert to PDF.vbs
' SendTo launcher - calls Python script with hidden window
' VBScript is used because it can hide the console window completely

Set objShell = CreateObject("WScript.Shell")

strPython = "C:\Users\Arcueid\.workbuddy\binaries\python\envs\img2pdf\Scripts\python.exe"
strScript = "C:\Users\Arcueid\AppData\Local\Scripts\ConvertImagesToPdf.py"

' Build arguments from command line (file paths from SendTo)
strArgs = ""
For i = 0 To WScript.Arguments.Count - 1
    strArgs = strArgs & " """ & WScript.Arguments(i) & """"
Next

' Run Python with hidden window (0 = hidden, False = don't wait)
objShell.Run """" & strPython & """ """ & strScript & """" & strArgs, 0, False

Set objShell = Nothing