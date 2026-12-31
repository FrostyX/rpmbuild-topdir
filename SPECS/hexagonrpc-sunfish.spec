%global forgeurl https://github.com/linux-msm/hexagonrpc
%global commit 23a69640bf10dc498226c602c5b5db11d8cb3d8e

%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global debug_package %{nil}
%forgemeta -a

Name: hexagonrpc-sunfish
Version: 0.4.0
Release: 1%{?dist}
Summary: Sensors support for Pixel 4a

License: GPL-3.0-or-later
URL: %{forgeurl}
Source: %{forgesource}

Patch0: https://raw.githubusercontent.com/miromraz/mobian-pixel4a-port/refs/heads/master/docs/hexagonrpc-series/0001-hexagonrpcd-ADSP-sensor-registry-support-for-Pixel-4.patch
Patch1: https://raw.githubusercontent.com/miromraz/mobian-pixel4a-port/refs/heads/master/docs/hexagonrpc-series/0002-hexagonrpcd-fix-heap-overflow-in-apps_std_stat-in-pl.patch
Patch2: https://raw.githubusercontent.com/miromraz/mobian-pixel4a-port/refs/heads/master/docs/hexagonrpc-series/0003-hexagonrpcd-serve-sns_registry-platform-values-raw-s.patch

BuildRequires: gcc
BuildRequires: make
BuildRequires: meson >= 1.1
BuildRequires: ninja-build
BuildRequires: pkgconf-pkg-config

%description
TODO


%prep
%autosetup -p1 -n hexagonrpc-%{commit}


%build
%meson
%meson_build


%install
%meson_install


%files
%doc README.md
%license COPYING
%{_bindir}/hexagonrpcd
%{_libdir}/libhexagonrpc.so
%{_libdir}/libhexagonrpc.so.0.4
%{_libexecdir}/hexagonrpc/chrecd
%{_mandir}/man1/hexagonrpcd.1*


%changelog
* Thu Dec 31 2026 Jakub Kadlcik <frostyx@email.cz>
- Initial package
