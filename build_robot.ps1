$ErrorActionPreference = 'Stop'
$taskRoot = $PSScriptRoot
$compilerRoot = 'D:/TOOl/CCS/ccs/tools/compiler/ti-cgt-armllvm_4.0.4.LTS'
$sdkRoot = 'C:/TI/mspm0_sdk_2_11_00_07'
$projectDir = Join-Path $taskRoot 'MSPM0L1306_bishe_GOG'
$buildDir = Join-Path $projectDir 'Debug'
$compiler = Join-Path $compilerRoot 'bin/tiarmclang.exe'
Push-Location $buildDir
try {
    $common = @('-march=thumbv6m','-mcpu=cortex-m0plus','-mfloat-abi=soft','-mlittle-endian','-mthumb','-O2','-g','-Wall','-Wextra','@device.opt',"-I$projectDir","-I$buildDir","-I$sdkRoot/source","-I$sdkRoot/source/third_party/CMSIS/Core/Include")
    $sources = @('../empty.c','../aht20.c','ti_msp_dl_config.c',"$sdkRoot/source/ti/devices/msp/m0p/startup_system_files/ticlang/startup_mspm0l130x_ticlang.c")
    $objects = @()
    foreach ($source in $sources) {
        $obj = [IO.Path]::GetFileNameWithoutExtension($source)+'.o'
        & $compiler @common -c $source -o $obj
        if ($LASTEXITCODE -ne 0) { throw "Compilation failed: $source" }
        $objects += $obj
    }
    & $compiler @common @objects "-Wl,-i$sdkRoot/source" "-Wl,-i$compilerRoot/lib" '-Wl,-ldevice_linker.cmd' "$sdkRoot/source/ti/driverlib/lib/ticlang/m0p/mspm0l11xx_l13xx/driverlib.a" '-Wl,-llibc.a' '-Wl,--rom_model' '-Wl,-mMSPM0L1306_bishe_GOG.map' -o MSPM0L1306_bishe_GOG.out
    if ($LASTEXITCODE -ne 0) { throw 'Link failed' }
    & "$compilerRoot/bin/tiarmobjcopy.exe" -O ihex MSPM0L1306_bishe_GOG.out robot_main.hex
    if ($LASTEXITCODE -ne 0) { throw 'HEX generation failed' }
    Write-Output 'Built Debug/robot_main.hex (MAIN flash only, no NONMAIN sections).'
} finally { Pop-Location }
