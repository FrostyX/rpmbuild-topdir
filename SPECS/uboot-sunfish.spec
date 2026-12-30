%global forgeurl https://github.com/sm7150-mainline/u-boot
%global commit f8c04469e8284aa2f1691a30aa3b7dc59fa0b8cd

%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global debug_package %{nil}
%forgemeta -a


Name: uboot-sunfish
Version: 0
Release: 1%{?dist}
Summary: U-Boot bootloader for Pixel 4a
License: GPL-2.0-or-later

URL: %{forgeurl}
Source: %{forgesource}
ExclusiveArch: aarch64

Requires: bash
Requires: coreutils
Requires: util-linux
BuildRequires: bc
BuildRequires: bison
BuildRequires: dtc
BuildRequires: flex
BuildRequires: gcc
BuildRequires: gnutls-devel
BuildRequires: libuuid-devel
BuildRequires: make
BuildRequires: openssl-devel
BuildRequires: openssl3-devel
BuildRequires: openssl3-devel-engine
BuildRequires: python3
BuildRequires: python3-devel
BuildRequires: python3-pyelftools
BuildRequires: python3-pyyaml
BuildRequires: python3-setuptools
BuildRequires: swig
BuildRequires: binutils-aarch64-linux-gnu
BuildRequires: gcc-aarch64-linux-gnu
BuildRequires: binutils-openrisc-linux-gnu
BuildRequires: gcc-openrisc-linux-gnu
BuildRequires: xxd


%description
%{summary}


%prep
%autosetup -n u-boot-%{commit}


%build
%{__make} -j${RPM_BUILD_NCPUS} O=.output \
    qcom_defconfig qcom-phone.config tauchgang.config

%{__make} -j${RPM_BUILD_NCPUS} O=.output \
    CONFIG_DEFAULT_DEVICE_TREE=qcom/sm7150-google-sunfish

gzip -9 -c .output/u-boot-nodtb.bin > u-boot-sunfish.bin
cat .output/dts/upstream/src/arm64/qcom/sm7150-google-sunfish.dtb \
    >> u-boot-sunfish.bin


%install
install -Dm 0644 u-boot-sunfish.bin \
    %{buildroot}%{_datadir}/uboot/sunfish/u-boot-sunfish.bin


%files
%doc README
%license Licenses/README
%{_datadir}/uboot/sunfish/u-boot-sunfish.bin


%changelog
* Wed Dec 30 2026 Jakub Kadlcik <frostyx@email.cz> - 0-1
- Initial package
