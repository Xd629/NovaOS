#!/bin/bash
set -e
export DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
apt-get update -q
apt-get install -y -q --reinstall /tmp/novaos-icons_3.0.0_all.deb /tmp/novaos-desktop_3.0.0_all.deb
# live user: show installer + defaults
rm -f /etc/skel/Desktop/pliki.desktop
apt-get clean; rm -rf /var/lib/apt/lists/*
dpkg -l novaos-icons novaos-desktop | tail -2
cat /usr/lib/os-release | head -2
