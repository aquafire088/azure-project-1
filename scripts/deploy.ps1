# Deploy Azure IaaS Web Server
. "$PSScriptRoot\_init.ps1"
$RESOURCE_GROUP = "rg-webserver-prod"
$LOCATION       = "canadacentral"
$VM_NAME        = "vm-nginx-web"
$VM_SIZE        = "Standard_B2ls_v2"
$ADMIN_USER     = "azureuser"
$IMAGE          = "Ubuntu2204"

Write-Host ""
Write-Host "=== Azure IaaS Web Server Deployment ===" -ForegroundColor Cyan
Write-Host "  Resource Group : $RESOURCE_GROUP"
Write-Host "  Location       : $LOCATION (East US)"
Write-Host "  VM Name        : $VM_NAME"
Write-Host "  VM Size        : $VM_SIZE (~`$8/month)"
Write-Host "  OS Image       : Ubuntu 22.04 LTS"
Write-Host "  Web Server     : Nginx (via cloud-init)"
Write-Host ""

# ── Step 1: Resource Group ──────────────────────────────────────────
Write-Host "[1/4] Creating Resource Group..." -ForegroundColor Yellow
Write-Host "  A Resource Group is a logical container for all related Azure resources."
az group create --name $RESOURCE_GROUP --location $LOCATION --output table
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: Failed to create resource group" -ForegroundColor Red; exit 1 }

# ── Step 2: Create VM ───────────────────────────────────────────────
Write-Host ""
Write-Host "[2/4] Creating Virtual Machine (3-5 minutes)..." -ForegroundColor Yellow
Write-Host "  Azure will create: VNet, Subnet, NIC, Public IP, NSG, and the VM."
Write-Host "  cloud-init.yml will auto-install Nginx on first boot."

$cloudInitPath = Join-Path $PSScriptRoot "cloud-init.yml"
az vm create `
    --resource-group $RESOURCE_GROUP `
    --name $VM_NAME `
    --image $IMAGE `
    --size $VM_SIZE `
    --admin-username $ADMIN_USER `
    --generate-ssh-keys `
    --custom-data $cloudInitPath `
    --output table

if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: Failed to create VM" -ForegroundColor Red; exit 1 }

# ── Step 3: Open port 80 ────────────────────────────────────────────
Write-Host ""
Write-Host "[3/4] Opening port 80 (HTTP)..." -ForegroundColor Yellow
Write-Host "  Adding an NSG (Network Security Group) inbound rule for HTTP traffic."
az vm open-port `
    --resource-group $RESOURCE_GROUP `
    --name $VM_NAME `
    --port 80 `
    --priority 1001
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: Failed to open port 80" -ForegroundColor Red; exit 1 }

# ── Step 4: Get Public IP ───────────────────────────────────────────
Write-Host ""
Write-Host "[4/4] Retrieving Public IP address..." -ForegroundColor Yellow
$IP = az vm show `
    --resource-group $RESOURCE_GROUP `
    --name $VM_NAME `
    --show-details `
    --query publicIps `
    --output tsv

# Save IP for other scripts
$IP | Out-File -FilePath (Join-Path $PSScriptRoot "..\\.vm-ip") -Encoding utf8 -NoNewline

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  DEPLOYMENT COMPLETE!" -ForegroundColor Green
Write-Host "  Public IP : $IP" -ForegroundColor Green
Write-Host "  URL       : http://$IP" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Note: Nginx may take 2-3 minutes to finish starting." -ForegroundColor Yellow
Write-Host "Run 'make test' to verify the web server is responding."
Write-Host ""
