# Git Setup and Push Commands for Windows PowerShell
# Author: Shraddha Khandelwal
# Repository: https://github.com/shraddhakhandelwal/Image-Classification-with-CNN-From-Scratch-.git

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "GitHub Repository Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Navigate to project directory
$projectPath = "c:\Users\Nagnath\New folder (11)"
Set-Location $projectPath

Write-Host "Step 1: Initializing Git Repository..." -ForegroundColor Yellow
git init

Write-Host "`nStep 2: Configuring Git User..." -ForegroundColor Yellow
git config user.name "Shraddha Khandelwal"
git config user.email "your-email@example.com"  # Replace with actual email

Write-Host "`nStep 3: Adding Remote Repository..." -ForegroundColor Yellow
git remote add origin https://github.com/shraddhakhandelwal/Image-Classification-with-CNN-From-Scratch-.git

Write-Host "`nStep 4: Adding All Files..." -ForegroundColor Yellow
git add .

Write-Host "`nStep 5: Creating Initial Commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Complete CNN Image Classification project

- Custom CNN architecture built from scratch
- CIFAR-10 dataset implementation
- Comprehensive training and evaluation pipeline
- Interactive web dashboard
- Complete documentation and visualizations
- Author: Shraddha Khandelwal"

Write-Host "`nStep 6: Setting Main Branch..." -ForegroundColor Yellow
git branch -M main

Write-Host "`nStep 7: Pushing to GitHub..." -ForegroundColor Yellow
Write-Host "Note: You may be prompted for GitHub credentials" -ForegroundColor Cyan
git push -u origin main

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "✓ Repository Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host "`nYour project is now available at:" -ForegroundColor Cyan
Write-Host "https://github.com/shraddhakhandelwal/Image-Classification-with-CNN-From-Scratch-" -ForegroundColor Yellow
Write-Host "`n"
