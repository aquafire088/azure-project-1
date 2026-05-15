# Create Azure Blob Storage account and container
. "$PSScriptRoot\_init.ps1"

$RESOURCE_GROUP  = "rg-webserver-prod"
$LOCATION        = "canadacentral"
$STORAGE_ACCOUNT = "stwebserver0021"
$CONTAINER       = "uploads"

Write-Host ""
Write-Host "=== Setting up Azure Blob Storage ===" -ForegroundColor Cyan

Write-Host ""
Write-Host "[1/3] Registering Microsoft.Storage provider..." -ForegroundColor Yellow
az provider register --namespace Microsoft.Storage

Write-Host ""
Write-Host "[2/3] Creating storage account..." -ForegroundColor Yellow
az storage account create `
    --name $STORAGE_ACCOUNT `
    --resource-group $RESOURCE_GROUP `
    --location $LOCATION `
    --sku Standard_LRS `
    --output table

Write-Host ""
Write-Host "[3/3] Creating blob container..." -ForegroundColor Yellow
az storage container create `
    --name $CONTAINER `
    --account-name $STORAGE_ACCOUNT `
    --output table

Write-Host ""
Write-Host "=== Storage Ready! ===" -ForegroundColor Green
Write-Host "  Account   : $STORAGE_ACCOUNT"
Write-Host "  Container : $CONTAINER"
Write-Host ""
Write-Host "Connection string:" -ForegroundColor Yellow
az storage account show-connection-string `
    --name $STORAGE_ACCOUNT `
    --resource-group $RESOURCE_GROUP `
    --output tsv
Write-Host ""
