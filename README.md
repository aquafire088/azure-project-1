# Azure IaaS Web Server — Project 1

**AZ-900 Certification Portfolio Project**
Deployed a Linux VM on Azure with Nginx web server using Azure CLI and cloud-init.

---

## Architecture

```
Internet
    │
    ▼
[Public IP]
    │
[NSG - port 80 open]
    │
[Virtual Network / Subnet]
    │
[VM: Ubuntu 22.04 + Nginx]
```

| Resource | Name | Details |
|---|---|---|
| Resource Group | rg-webserver-prod | East US |
| Virtual Machine | vm-nginx-web | Standard_B1s (1 vCPU, 1GB RAM) |
| OS | Ubuntu 22.04 LTS | — |
| Web Server | Nginx | Auto-configured via cloud-init |
| Public IP | Dynamic | Assigned at VM creation |
| NSG Rule | HTTP inbound | Port 80, priority 1001 |

**Cost:** ~$8/month (Standard_B1s in East US)

---

## Quick Start

```powershell
# Verify setup
make verify

# Deploy (3-5 min)
make deploy

# Check VM status
make status

# Test web server
make test

# Tear down (saves credits)
make teardown
```

> If `make` is not installed, run the scripts directly:
> `powershell -ExecutionPolicy Bypass -File scripts\verify.ps1`

---

## Azure Concepts Demonstrated (AZ-900)

- **IaaS (Infrastructure as a Service):** Renting a VM from Azure rather than owning physical hardware
- **Resource Group:** Logical container to manage related Azure resources together
- **Virtual Network (VNet):** Private network inside Azure — isolates your VM
- **Network Security Group (NSG):** Azure firewall — controls inbound/outbound traffic rules
- **Public IP:** Allows internet access to your VM
- **cloud-init:** Industry-standard way to configure Linux VMs on first boot
- **Azure CLI:** Command-line tool to manage Azure resources programmatically

---

## What I Built

1. Created an Azure Resource Group in East US region
2. Provisioned a Standard_B1s Ubuntu 22.04 VM
3. Used cloud-init to automatically install and start Nginx on boot
4. Configured NSG to allow HTTP traffic on port 80
5. Verified the web server responds to HTTP requests

---

## Files

```
azure-project-1/
├── Makefile                 # Task runner
├── README.md                # This file
└── scripts/
    ├── cloud-init.yml       # VM bootstrap: installs Nginx
    ├── verify.ps1           # Pre-flight checks
    ├── deploy.ps1           # Full deployment
    ├── status.ps1           # VM info
    ├── test.ps1             # HTTP test
    └── teardown.ps1         # Delete all resources
```

---

## Deployment Log

| Step | Command | Time |
|---|---|---|
| Verify | `make verify` | ~10 sec |
| Deploy | `make deploy` | ~5 min |
| Test | `make test` | ~5 sec |
| Teardown | `make teardown` | ~2 min |

---

*Deployed May 2026 | AZ-900 Exam: June 2026*
