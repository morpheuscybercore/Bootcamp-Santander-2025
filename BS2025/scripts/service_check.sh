#!/bin/bash
# Verifica serviços ativos no alvo

TARGET=$1

echo "[*] Checking services on $TARGET"

# FTP
echo "[+] Testing FTP"
nc -zv $TARGET 21

# SSH
echo "[+] Testing SSH"
nc -zv $TARGET 22

# HTTP
echo "[+] Testing HTTP"
curl -I http://$TARGET 2>/dev/null | head -1

# SMB
echo "[+] Testing SMB"
smbclient -L //$TARGET -N
