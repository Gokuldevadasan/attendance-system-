$paths = @('D:\','C:\Users\GOKUL\')
foreach ($p in $paths) {
    Write-Output "Searching $p ..."
    if (Test-Path $p) {
        Get-ChildItem -Path $p -Filter python.exe -Recurse -ErrorAction SilentlyContinue |
            Where-Object { $_.FullName -match '\\.venv\\\\|\\\\venv\\\\|\\\\env\\\\' } |
            Select-Object -First 50 -ExpandProperty FullName
    }
    else {
        Write-Output "$p not present"
    }
}
