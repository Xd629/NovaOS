#!/bin/bash
set -e
export DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
apt-get update -q
apt-get install -y -q /tmp/novaos-desktop_3.5.2_all.deb
apt-get install -y -q open-vm-tools open-vm-tools-desktop flatpak
cp /tmp/show.qml /etc/calamares/branding/novaos/show.qml
update-alternatives --query default.plymouth | grep -E "^Value"
apt-get clean; rm -rf /var/lib/apt/lists/*
dpkg -l novaos-desktop open-vm-tools-desktop flatpak | tail -3
grep -E "version|Name" /etc/calamares/branding/novaos/branding.desc | head -4
ls -la /boot/initrd.img-*
