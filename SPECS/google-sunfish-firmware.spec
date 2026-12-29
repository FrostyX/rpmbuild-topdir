%global forgeurl https://github.com/sm7150-mainline/firmware-google-sunfish
%global commit fe63598e1bd9884bd68ba89e4670dae4d70b1e3e

%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global debug_package %{nil}
%forgemeta -a

Name: google-sunfish-firmware
Version: 0
Release: 1%{?dist}
Summary: Firmware for Google Pixel 4a

License: TBD
URL: %{forgeurl}
Source: %{forgesource}

BuildRequires: atheros-firmware
Requires: atheros-firmware

%description
TBD


%prep
%autosetup -n firmware-google-sunfish-%{commit}


%build


%install
mkdir -p %{buildroot}%{_prefix}/lib
cp -a ./usr/* %{buildroot}%{_prefix}/
cp -a ./lib/* %{buildroot}%{_prefix}/lib/


%files
# %%license add-license-file-here
# %%doc add-docs-here
%{_datadir}/qcom/sm7150/Google/sunfish/
%{_prefix}/lib/firmware/qcom/sm7150/google/sunfish/
%{_prefix}/lib/firmware/qca/crbtfw01.tlv
%{_prefix}/lib/firmware/qca/crnv01.bin


%changelog
* Tue Dec 29 2026 Jakub Kadlcik <frostyx@email.cz>
- Initial package
