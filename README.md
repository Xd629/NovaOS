# NovaOS – kanał aktualizacji

Ta gałąź jest używana przez **Nova Update** w NovaOS 3.0+.

- `channel.json` – lista wersji (najnowsza pierwsza)
- `pool/` – paczki `.deb`
- `install.sh` – aktualizacja NovaOS 2.0 do najnowszej wersji bez reinstalacji:

```
wget -qO- https://raw.githubusercontent.com/Xd629/NovaOS/updates/install.sh | sudo bash
```
