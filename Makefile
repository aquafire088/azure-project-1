# Azure IaaS Web Server - Project 1
# AZ-900 Learning Project | Budget: ~$8/month

.PHONY: verify deploy status test teardown

verify:
	powershell -ExecutionPolicy Bypass -File scripts\verify.ps1

deploy:
	powershell -ExecutionPolicy Bypass -File scripts\deploy.ps1

status:
	powershell -ExecutionPolicy Bypass -File scripts\status.ps1

test:
	powershell -ExecutionPolicy Bypass -File scripts\test.ps1

storage:
	powershell -ExecutionPolicy Bypass -File scripts\setup-storage.ps1

alert:
	powershell -ExecutionPolicy Bypass -File scripts\setup-alert.ps1

teardown:
	powershell -ExecutionPolicy Bypass -File scripts\teardown.ps1
