# ==============================================================================
# Script Cài đặt Tự động MausBot Teacher Kit (Trường Xanh Tuệ Đức)
# Tự động thiết lập môi trường độc lập tại %LOCALAPPDATA%\MausBotTeacherKit\
# ==============================================================================
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ErrorActionPreference = "Stop"

$installDir = Join-Path $env:LOCALAPPDATA "MausBotTeacherKit"
$binDir = Join-Path $installDir "bin"
$venvDir = Join-Path $installDir ".venv"
$logFile = Join-Path $installDir "install.log"

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "  MAUSBOT TEACHER KIT — TRƯỜNG XANH TUỆ ĐỨC" -ForegroundColor Green
Write-Host "  Tự động cài đặt & cấu hình 3 Pipeline A-Z" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "Thư mục cài đặt: $installDir" -ForegroundColor Yellow

New-Item -ItemType Directory -Path $installDir -Force | Out-Null
New-Item -ItemType Directory -Path $binDir -Force | Out-Null
Start-Transcript -Path $logFile -Append -Force

# 1. Kiểm tra Python
Write-Host "`n[1/5] Kiểm tra môi trường Python..." -ForegroundColor Yellow
$systemPython = Get-Command python -ErrorAction SilentlyContinue
if (-not $systemPython) {
    Write-Host "LỖI: Chưa tìm thấy Python trên máy. Vui lòng cài đặt Python >= 3.10." -ForegroundColor Red
    Stop-Transcript
    exit 1
}
Write-Host "Đã tìm thấy Python: $($systemPython.Source)" -ForegroundColor Green

# 2. Khởi tạo môi trường ảo độc lập (Venv)
Write-Host "`n[2/5] Khởi tạo môi trường ảo Python venv độc lập..." -ForegroundColor Yellow
if (-not (Test-Path (Join-Path $venvDir "Scripts\python.exe"))) {
    & $systemPython.Source -m venv $venvDir
    Write-Host "Đã tạo venv tại: $venvDir" -ForegroundColor Green
} else {
    Write-Host "Môi trường ảo venv đã tồn tại sẵn." -ForegroundColor Green
}

$venvPython = Join-Path $venvDir "Scripts\python.exe"
$venvPip = Join-Path $venvDir "Scripts\pip.exe"

# 3. Cài đặt các thư viện lõi cho cả 3 Pipeline
Write-Host "`n[3/5] Cài đặt các thư viện Python: python-pptx, pillow, numpy, scipy, vieneu..." -ForegroundColor Yellow
& $venvPython -m pip install --upgrade pip
& $venvPip install python-pptx pillow numpy scipy vieneu

# 4. Kiểm tra hoặc sao chép FFmpeg / ffprobe
Write-Host "`n[4/5] Kiểm tra công cụ FFmpeg & ffprobe..." -ForegroundColor Yellow
$targetFfmpeg = Join-Path $binDir "ffmpeg.exe"
$targetFfprobe = Join-Path $binDir "ffprobe.exe"

if (-not (Test-Path $targetFfmpeg)) {
    # Kiểm tra trong PATH hệ thống hoặc các thư mục chuẩn
    $foundFfmpeg = Get-Command ffmpeg -ErrorAction SilentlyContinue
    if ($foundFfmpeg) {
        Copy-Item $foundFfmpeg.Source $targetFfmpeg -Force
        Write-Host "Đã sao chép FFmpeg từ hệ thống vào: $targetFfmpeg" -ForegroundColor Green
    } else {
        # Fallback kiểm tra các thư mục LocalAppData sẵn có
        $fallbackFfmpeg = Join-Path $env:LOCALAPPDATA "MausBotVideoFactory\bin\ffmpeg.exe"
        if (Test-Path $fallbackFfmpeg) {
            Copy-Item $fallbackFfmpeg $targetFfmpeg -Force
            Copy-Item (Join-Path $env:LOCALAPPDATA "MausBotVideoFactory\bin\ffprobe.exe") $targetFfprobe -Force
            Write-Host "Đã kế thừa FFmpeg từ MausBotVideoFactory." -ForegroundColor Green
        } else {
            Write-Host "CẢNH BÁO: Chưa tìm thấy ffmpeg.exe trong bin. Vui lòng đặt ffmpeg.exe vào $binDir." -ForegroundColor Yellow
        }
    }
} else {
    Write-Host "FFmpeg đã sẵn sàng trong thư mục bin." -ForegroundColor Green
}

# 5. Khởi tạo cấu hình chuẩn config.json
Write-Host "`n[5/5] Sinh tệp cấu hình chuẩn độc lập..." -ForegroundColor Yellow
$configFile = Join-Path $installDir "config.json"
$configData = @{
    installation_dir = $installDir
    venv_python = $venvPython
    ffmpeg_bin = $targetFfmpeg
    ffprobe_bin = $targetFfprobe
    pipelines = @{
        slide = $true
        video = $true
        brain_distillery = $true
    }
    school_name = "Hệ thống Trường Xanh Tuệ Đức"
} | ConvertTo-Json -Depth 4
[System.IO.File]::WriteAllText($configFile, $configData, [System.Text.Encoding]::UTF8)
Write-Host "Đã lưu cấu hình tại: $configFile" -ForegroundColor Green

Stop-Transcript
Write-Host "`n==========================================================" -ForegroundColor Green
Write-Host "  CÀI ĐẶT HOÀN TẤT! MAUSBOT TEACHER KIT ĐÃ SẴN SÀNG." -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Green
