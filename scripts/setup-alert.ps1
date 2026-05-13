# Create Azure Monitor CPU alert for the VM
. "$PSScriptRoot\_init.ps1"

$RESOURCE_GROUP = "rg-webserver-prod"
$VM_NAME        = "vm-nginx-web"
$LOCATION       = "canadacentral"
$EMAIL          = "mohamalki0987@gmail.com"
$ACTION_GROUP   = "ag-email-alert"
$ALERT_NAME     = "cpu-high-alert"

Write-Host ""
Write-Host "=== Setting up Azure Monitor CPU Alert ===" -ForegroundColor Cyan

# Step 1: Get VM resource ID
Write-Host ""
Write-Host "[1/3] Getting VM resource ID..." -ForegroundColor Yellow
$VM_ID = & az vm show --resource-group $RESOURCE_GROUP --name $VM_NAME --query id --output tsv
Write-Host "  VM ID: $VM_ID"

# Step 2: Create Action Group (who gets notified)
Write-Host ""
Write-Host "[2/3] Creating Action Group (email notification)..." -ForegroundColor Yellow
az monitor action-group create `
    --resource-group $RESOURCE_GROUP `
    --name $ACTION_GROUP `
    --short-name "cpualert" `
    --action email admin $EMAIL `
    --output table

# Step 3: Create Alert Rule
Write-Host ""
Write-Host "[3/3] Creating CPU alert rule (triggers at 80%)..." -ForegroundColor Yellow
az monitor metrics alert create `
    --name $ALERT_NAME `
    --resource-group $RESOURCE_GROUP `
    --scopes $VM_ID `
    --condition "avg Percentage CPU > 80" `
    --window-size 5m `
    --evaluation-frequency 1m `
    --action $ACTION_GROUP `
    --description "Alert when CPU exceeds 80% for 5 minutes" `
    --output table

Write-Host ""
Write-Host "=== Alert Created! ===" -ForegroundColor Green
Write-Host "  Rule    : $ALERT_NAME"
Write-Host "  Trigger : CPU > 80% for 5 minutes"
Write-Host "  Notify  : $EMAIL"
Write-Host ""
