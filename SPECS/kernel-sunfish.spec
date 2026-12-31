%global forgeurl https://github.com/sm7150-mainline/linux
%global commit fd78d17954a86ea6ceb0c535e618ea129e09f8dd

%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global debug_package %{nil}
%forgemeta -a


Name: kernel-sunfish
# ExclusiveArch: aarch64
Version: 7.1.0
Release: 1%{?dist}
Summary: TODO

URL: %{forgeurl}
Source0: %{forgesource}
Source1: https://raw.githubusercontent.com/miromraz/mobian-pixel4a-port/refs/heads/master/kernel-config-7.1.0-rc3-sm7150.txt
License: GPL

Provides: kernel = %{version}-%{release}
Provides: kernel-core = %{version}-%{release}
Provides: kernel-modules = %{version}-%{release}

BuildRequires: kmod
BuildRequires: bash
BuildRequires: coreutils
BuildRequires: tar
BuildRequires: git-core
BuildRequires: which
BuildRequires: bzip2
BuildRequires: xz
BuildRequires: findutils
BuildRequires: m4
BuildRequires: perl-interpreter
BuildRequires: perl-Carp
BuildRequires: perl-devel
BuildRequires: perl-generators
BuildRequires: make
BuildRequires: diffutils
BuildRequires: gawk
BuildRequires: zstd
BuildRequires: gcc
BuildRequires: binutils
BuildRequires: redhat-rpm-config
BuildRequires: hmaccalc
BuildRequires: bison
BuildRequires: flex
BuildRequires: gcc-c++
BuildRequires: rust
BuildRequires: rust-src
BuildRequires: bindgen
BuildRequires: rustfmt
BuildRequires: clippy
BuildRequires: net-tools
BuildRequires: hostname
BuildRequires: bc
BuildRequires: elfutils-devel
BuildRequires: dwarves
BuildRequires: python3
BuildRequires: python3-devel
BuildRequires: python3-pyyaml
BuildRequires: glibc-static
BuildRequires: rsync
BuildRequires: opencsd-devel >= 1.0.0
BuildRequires: openssl-devel
Requires: dracut >= 027
Requires: bash
Requires: coreutils
Requires: systemd

%description
Mainline kernel for Pixel 4a

%prep
# tar -xzf %%{SOURCE1}
# cd linux-%%{_tag}
%autosetup -n linux-%{commit}
cp %{SOURCE1} arch/arm64/configs/sunfish.config
cp %{SOURCE1} .config

%build
# cd linux-%%{_tag}
# make defconfig sm7150.config -j`nproc`
# make EXTRAVERSION="-%%{release}" -j`nproc`

make olddefconfig
make -j"$(nproc)" all modules

%install
# cd linux-%%{_tag}
uname_r=$(make EXTRAVERSION="-%{release}" kernelrelease)

make EXTRAVERSION="-%{release}" \
     INSTALL_MOD_PATH=%{buildroot}/usr \
     INSTALL_HDR_PATH=%{buildroot}/usr \
     modules_install headers_install

install -d                                            %{buildroot}/usr/lib/modules/$uname_r/dtb/
install -Dm644 arch/arm64/boot/dts/qcom/sm7150-*.dtb  %{buildroot}/usr/lib/modules/$uname_r/dtb/
install -Dm644 arch/arm64/boot/vmlinuz                %{buildroot}/usr/lib/modules/$uname_r/vmlinuz
install -Dm644 System.map                             %{buildroot}/usr/lib/modules/$uname_r/System.map
install -Dm644 .config                                %{buildroot}/usr/lib/modules/$uname_r/config

install -d %{buildroot}/usr/lib/kernel
install -d %{buildroot}/usr/lib/ostree-boot

rm %{buildroot}/usr/lib/modules/%{version}*/build

%files
/usr/lib/modules/%{version}*

%posttrans
dracut -f --kver %{version}-%{release} /usr/lib/modules/%{version}-%{release}/initramfs.img
kernel-install add %{version}-%{release} /usr/lib/modules/%{version}-%{release}/vmlinuz /usr/lib/modules/%{version}-%{release}/initramfs.img

%postun
kernel-install remove %{version}-%{release} /usr/lib/modules/%{version}-%{release}/vmlinuz

%package core
License: GPL
Summary: AIO package for linux kernel, modules and headers for sunfish platform.
Requires: kernel

%description core
Mainline kernel for sunfish platform.

%files core

# TODO Fix the subpackages ... the modules are provided by the main package now
%package modules
License: GPL
Summary: AIO package for linux kernel, modules and headers for sunfish platform.
Requires: kernel

%description modules
Mainline kernel for sunfish platform.

%files modules


%package devel
License: GPL
Summary: AIO package for linux kernel, modules and headers for sunfish platform.
Requires: kernel-headers

%description devel
Mainline kernel header for sunfish platform.

%files devel


%package headers
License: GPL
Summary: AIO package for linux kernel, modules and headers for sunfish platform.
Provides: kernel-devel = %{version}-%{release}

%description headers
Mainline kernel headers for sunfish platform.

%files headers
/usr/include


%package devel-matched
License: GPL
Summary: AIO package for linux kernel, modules and headers for sunfish platform.
Requires: kernel-devel
Requires: kernel-core

%description devel-matched
Mainline kernel headers for sunfish platform.

%files devel-matched


%changelog
* Thu Dec 31 2026 Jakub Kadlcik <frostyx@email.cz> - 7.1.0-1
- Initial package
