#!/bin/bash
# NovaOS -> najnowsza wersja bez reinstalacji (dla NovaOS 2.0 i nowszych).
# Uzycie:  wget -qO- https://raw.githubusercontent.com/Xd629/NovaOS/updates/install.sh | sudo bash
set -e
[ "$(id -u)" = 0 ] || { echo "Uruchom przez sudo"; exit 1; }
BASE=https://raw.githubusercontent.com/Xd629/NovaOS/updates
T=$(mktemp -d)
echo ">> Pobieranie informacji o wersji..."
wget -qO "$T/channel.json" "$BASE/channel.json"
python3 - "$T" <<'PY'
import json, sys, hashlib, urllib.request, os
t = sys.argv[1]
v = json.load(open(t + "/channel.json"))["versions"][0]
items = v.get("extra", []) + [dict(deb=v["deb"], sha256=v["sha256"], package="novaos-desktop")]
for it in items:
    name = it["deb"].rsplit("/", 1)[1]
    print(">> Pobieranie", name)
    data = urllib.request.urlopen(it["deb"]).read()
    if hashlib.sha256(data).hexdigest() != it["sha256"]:
        sys.exit("Plik %s jest uszkodzony, sprobuj ponownie" % name)
    open(os.path.join(t, name), "wb").write(data)
print(">> NovaOS", v["version"])
PY
echo ">> Instalowanie (to moze chwile potrwac)..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -q || true
apt-get install -y --allow-downgrades "$T"/*.deb
rm -rf "$T"
echo
echo "Gotowe! Wyloguj sie i zaloguj ponownie (albo uruchom ponownie komputer)."
