#!/bin/bash
set -e
cd "$(dirname "$0")"
C=build/chroot; I=build/image
cp -r overlay/extra $C/tmp/extra; cp post.sh $C/tmp/; rm -f $C/etc/resolv.conf; cp /etc/resolv.conf $C/etc/resolv.conf
for m in proc sys dev dev/pts; do mount --bind /$m $C/$m; done
chroot $C env http_proxy="$http_proxy" https_proxy="$https_proxy" /tmp/post.sh
for m in dev/pts dev sys proc; do umount -l $C/$m; done
rm -f $C/etc/resolv.conf; ln -s /run/NetworkManager/resolv.conf $C/etc/resolv.conf
rm -rf $I; mkdir -p $I/casper $I/boot/grub $I/.disk
cp $(ls $C/boot/vmlinuz-* | sort -V | tail -1) $I/casper/vmlinuz
cp $(ls $C/boot/initrd.img-* | sort -V | tail -1) $I/casper/initrd
echo "NovaOS 3.5.2 amd64" > $I/.disk/info
touch $I/novaos.marker
chroot $C dpkg-query -W --showformat='${Package} ${Version}\n' > $I/casper/filesystem.manifest
rm -f $I/casper/filesystem.squashfs
mksquashfs $C $I/casper/filesystem.squashfs -comp xz -noappend -e tmp/\*
du -sx --block-size=1 $C | cut -f1 > $I/casper/filesystem.size
cp art35/boot35.png $I/boot/grub/bg.png
cat > $I/boot/grub/grub.cfg <<G
search --no-floppy --set=root --file /novaos.marker
insmod all_video
insmod png
set gfxmode=auto
terminal_output gfxterm
background_image /boot/grub/bg.png
set color_normal=white/black
set color_highlight=black/light-cyan
set timeout=8
set default=0
menuentry "Uruchom NovaOS 3.5.2" {
  linux /casper/vmlinuz boot=casper quiet splash noprompt noeject locale=pl_PL.UTF-8 keyboard-configuration/layoutcode=pl ---
  initrd /casper/initrd
}
menuentry "Uruchom NovaOS (tryb bezpieczny grafiki)" {
  linux /casper/vmlinuz boot=casper nomodeset noprompt noeject locale=pl_PL.UTF-8 ---
  initrd /casper/initrd
}
G
grub-mkrescue -o NovaOS-3.5.2-amd64.iso $I -- -volid NOVAOS
ls -lh NovaOS-3.5.2-amd64.iso
