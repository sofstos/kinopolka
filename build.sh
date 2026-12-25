#!/bin/sh
set -e
V=$(cat VERSION)
rm -rf build dist; mkdir -p dist; cp -a pkg build
sed -i "s/^Version: .*/Version: $V/" build/DEBIAN/control
sed -i "s/Кинополка [0-9]*\.[0-9]*/Кинополка $V/" build/usr/bin/kinopolka
chmod 755 build/usr/bin/kinopolka build/DEBIAN/post*
dpkg-deb --root-owner-group -b build "dist/kinopolka_${V}_all.deb"
