# Azure IaaS Web Server — Project 1

**AZ-900 Certification Portfolio Project**
Deployed a Linux VM on Azure with Nginx + Flask live dashboard using Azure CLI and cloud-init.

**Live App:** http://20.63.82.177
**Built:** May 12-13, 2026 | **Exam:** June 2026

---

## What I Built

A real Linux server on Microsoft Azure running:
- **Nginx** — web server / reverse proxy
- **Flask** — Python web app showing live server stats
- **Live cost tracker** — real-time Azure billing display
- **Azure Monitor alert** — email notification when CPU > 80%

![Dashboard shows CPU, RAM, Disk, Uptime, and live Azure cost]

---

## Architecture

```
Internet
    │
    ▼
[Public IP: 20.63.82.177]
    │
[NSG — port 80 open, port 22 open]
    │
[Virtual Network 10.0.0.0/24 — Canada Central]
    │
[VM: Ubuntu 22.04 — Standard_B2ls_v2]
    │
    ├── Nginx (port 80) → reverse proxy →
    └── Flask app (port 5000) → live stats dashboard
```

---

## Azure Resources Created

| Resource | Name | Details |
|---|---|---|
| Resource Group | rg-webserver-prod | Canada Central |
| Virtual Machine | vm-nginx-web | Standard_B2ls_v2 (2 vCPU, 4GB RAM) |
| OS | Ubuntu 22.04 LTS | Azure Linux |
| Virtual Network | auto-created | 10.0.0.0/24 |
| Subnet | auto-created | 10.0.0.0/24 |
| Network Security Group | vm-nginx-webNSG | Port 22 + 80 open |
| Public IP | 20.63.82.177 | Dynamic |
| OS Disk | Managed disk | 30GB |
| Monitor Alert | cpu-high-alert | CPU > 80% → email |

**Cost:** ~$0.02/hour (~$14.40/month)

---

## AZ-900 Concepts Practiced

| Concept | How I Used It |
|---|---|
| **IaaS** | Rented a VM instead of owning hardware |
| **Resource Group** | Logical container for all project resources |
| **Virtual Network (VNet)** | Private network isolating the VM |
| **Network Security Group (NSG)** | Firewall rules — opened ports 80 and 22 |
| **Public IP** | Made the VM reachable from the internet |
| **cloud-init** | Auto-installed Nginx on first VM boot |
| **Azure CLI** | Deployed everything via command line |
| **VM Power States** | Learned Stopped vs Deallocated (billing difference) |
| **Azure Monitor** | Created CPU alert with email notification |
| **Action Group** | Defined who gets notified on alerts |

### Key Exam Concept — Stop vs Deallocate
| VM State | Still Billed? |
|---|---|
| Running | Yes |
| Stopped (OS shutdown only) | **Yes** |
| **Deallocated** | **No** |

---

## Project Files

```
azure-project-1/
├── Makefile                    # Task runner
├── README.md                   # This file
├── app/
│   └── app.py                  # Flask live stats dashboard
└── scripts/
    ├── _init.ps1               # Shared: adds Azure CLI to PATH
    ├── cloud-init.yml          # VM bootstrap: installs Nginx
    ├── verify.ps1              # Pre-flight checks
    ├── deploy.ps1              # Full VM deployment
    ├── setup-alert.ps1         # Creates Azure Monitor CPU alert
    ├── status.ps1              # VM info and power state
    ├── test.ps1                # HTTP test
    ├── deploy-app.ps1          # App deployment helper
    └── teardown.ps1            # Delete all resources
```

---

## How to Deploy

```powershell
# 1. Verify Azure CLI setup
powershell -ExecutionPolicy Bypass -File scripts\verify.ps1

# 2. Deploy VM (3-5 min)
powershell -ExecutionPolicy Bypass -File scripts\deploy.ps1

# 3. SSH in and install Flask app
ssh azureuser@<public-ip>

# 4. Set up monitoring alert
powershell -ExecutionPolicy Bypass -File scripts\setup-alert.ps1

# 5. Test web server
powershell -ExecutionPolicy Bypass -File scripts\test.ps1

# 6. Tear down (stop billing)
powershell -ExecutionPolicy Bypass -File scripts\teardown.ps1
```

---

## What the Dashboard Shows

- **CPU usage** — live percentage with visual bar
- **Memory usage** — used vs total RAM
- **Disk usage** — storage consumption
- **Uptime** — time since last boot
- **Azure Cost** — real-time session cost, hourly/daily/monthly rates
- **VM Info** — size, region, OS, IP

Auto-refreshes every 5 seconds.

---

## Challenges & Solutions

| Challenge | Solution |
|---|---|
| `Standard_B1s` capacity restricted globally | Upgraded to `Standard_B2ls_v2` |
| Azure CLI not in PowerShell PATH | Created `_init.ps1` shared loader |
| Network errors during deployment | Retry after connection reset |

---

## Tech Stack

- **Cloud:** Microsoft Azure
- **VM OS:** Ubuntu 22.04 LTS
- **Web Server:** Nginx
- **App:** Python 3 + Flask + psutil
- **Process Manager:** systemd
- **IaC:** Azure CLI + PowerShell scripts + cloud-init
- **Version Control:** Git + GitHub

---

*AZ-900 Portfolio Project | Built May 2026 | Exam June 2026*
