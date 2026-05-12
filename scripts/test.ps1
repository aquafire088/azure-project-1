# Test the Nginx web server
. "$PSScriptRoot\_init.ps1"
$RESOURCE_GROUP = "rg-webserver-prod"
$VM_NAME        = "vm-nginx-web"

Write-Host ""
Write-Host "=== Testing Web Server ===" -ForegroundColor Cyan

$IP = az vm show `
    --resource-group $RESOURCE_GROUP `
    --name $VM_NAME `
    --show-details `
    --query publicIps `
    --output tsv

if (-not $IP) {
    Write-Host "Could not retrieve IP. Has the VM been deployed? Run: make deploy" -ForegroundColor Red
    exit 1
}

Write-Host "  Public IP : $IP"
Write-Host "  URL       : http://$IP"
Write-Host ""
Write-Host "Sending HTTP request..." -ForegroundColor Yellow

try {
    $response = Invoke-WebRequest -Uri "http://$IP" -TimeoutSec 15 -UseBasicParsing
    Write-Host "  HTTP Status : $($response.StatusCode) OK" -ForegroundColor Green
    Write-Host ""
    Write-Host "SUCCESS: Nginx web server is running!" -ForegroundColor Green
    Write-Host "Open in browser: http://$IP" -ForegroundColor Cyan
} catch {
    $status = $_.Exception.Response.StatusCode.value__
    if ($status) {
        Write-Host "  HTTP Status : $status" -ForegroundColor Yellow
    } else {
        Write-Host "  Connection failed: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host ""
        Write-Host "Nginx may still be starting up (takes 2-3 min after deploy)." -ForegroundColor Yellow
        Write-Host "Try again shortly, or check VM status: make status"
    }
}
Write-Host ""
