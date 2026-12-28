$root = Join-Path (Split-Path $PSScriptRoot) '.toolchain'
$msvc = Join-Path $root 'msvc'
foreach ($line in Get-Content (Join-Path $msvc 'setup_x64.bat') -ErrorAction Stop) {
    if ($line -match '^set (\w+)=(.*)$') {
        $value = $Matches[2].Replace('%~dp0', "$msvc\").Replace('%PATH%', $env:PATH)
        Set-Item "env:$($Matches[1])" $value
    }
}
$env:PATH = "$root\llvm\bin;$root\cmake\bin;$root\ninja;$env:PATH"
