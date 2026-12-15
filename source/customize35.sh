#!/bin/bash
set -e
export DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
apt-get update -q
apt-get install -y -q --reinstall /tmp/novaos-icons_3.0.0_all.deb /tmp/novaos-desktop_3.5.0_all.deb
apt-get install -y -q ubuntu-drivers-common pciutils os-prober
# installer: never preselect "erase disk" (dual-boot with Windows!), show boot menu 10s
sed -i -E 's/^(\s*)initialPartitioningChoice:.*/\1initialPartitioningChoice: none/' /etc/calamares/modules/partition.conf
sed -i -E 's/(GRUB_TIMEOUT:\s*).*/\1"10"/' /etc/calamares/modules/grubcfg.conf
grep -n "initialPartitioningChoice" /etc/calamares/modules/partition.conf
grep -n "TIMEOUT" /etc/calamares/modules/grubcfg.conf
rm -f /etc/skel/Desktop/pliki.desktop
apt-get clean; rm -rf /var/lib/apt/lists/*
dpkg -l novaos-icons novaos-desktop ubuntu-drivers-common | tail -3
cat /usr/lib/os-release | head -2
