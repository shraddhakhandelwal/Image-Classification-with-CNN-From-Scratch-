# Project Packaging Script
# Run this to create a distributable ZIP file

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "CNN Image Classification - Package Creator" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$projectName = "cnn-image-classification"
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$zipName = "${projectName}_${timestamp}.zip"

# Files and folders to include
$includeItems = @(
    "README.md",
    "SETUP.md",
    "QUICKSTART.md",
    "requirements.txt",
    ".gitignore",
    "notebooks",
    "src",
    "web",
    "models/.gitkeep",
    "results/.gitkeep",
    "reports/.gitkeep"
)

Write-Host "Creating package: $zipName" -ForegroundColor Yellow
Write-Host ""

# Check if we're in the right directory
if (-not (Test-Path "README.md")) {
    Write-Host "Error: Please run this script from the project root directory" -ForegroundColor Red
    exit 1
}

# Create temporary directory for packaging
$tempDir = "temp_package"
if (Test-Path $tempDir) {
    Remove-Item $tempDir -Recurse -Force
}
New-Item -ItemType Directory -Path $tempDir | Out-Null

Write-Host "Copying files..." -ForegroundColor Green

# Copy files
foreach ($item in $includeItems) {
    if (Test-Path $item) {
        $destination = Join-Path $tempDir $item
        $destDir = Split-Path $destination -Parent
        
        if (-not (Test-Path $destDir)) {
            New-Item -ItemType Directory -Path $destDir -Force | Out-Null
        }
        
        if (Test-Path $item -PathType Container) {
            Copy-Item $item $destination -Recurse -Force
            Write-Host "  ✓ Copied: $item" -ForegroundColor Gray
        } else {
            Copy-Item $item $destination -Force
            Write-Host "  ✓ Copied: $item" -ForegroundColor Gray
        }
    }
}

# Create ZIP file
Write-Host ""
Write-Host "Creating ZIP archive..." -ForegroundColor Green

if (Test-Path $zipName) {
    Remove-Item $zipName -Force
}

Compress-Archive -Path "$tempDir\*" -DestinationPath $zipName -Force

# Clean up
Remove-Item $tempDir -Recurse -Force

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "✓ Package created successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "File: $zipName" -ForegroundColor Yellow
Write-Host "Size: $([math]::Round((Get-Item $zipName).Length / 1MB, 2)) MB" -ForegroundColor Yellow
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "1. Extract the ZIP file" -ForegroundColor White
Write-Host "2. Follow instructions in SETUP.md" -ForegroundColor White
Write-Host "3. Run the Jupyter notebook or Python scripts" -ForegroundColor White
Write-Host ""
Write-Host "Happy Training! 🚀" -ForegroundColor Magenta
