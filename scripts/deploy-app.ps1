# Deploy Flask stats app to the VM
. "$PSScriptRoot\_init.ps1"

$RESOURCE_GROUP = "rg-webserver-prod"
$VM_NAME        = "vm-nginx-web"

$IP = & az vm show --resource-group $RESOURCE_GROUP --name $VM_NAME --show-details --query publicIps --output tsv

Write-Host ""
Write-Host "=== Deploying Flask App to $IP ===" -ForegroundColor Cyan
Write-Host "SSH in and paste the contents of app/app.py manually."
Write-Host "Or use: scp app\app.py azureuser@${IP}:~/app/app.py"
Write-Host ""
Write-Host "Then restart the service:"
Write-Host "  ssh azureuser@$IP 'sudo systemctl restart flaskapp'"
Write-Host ""
