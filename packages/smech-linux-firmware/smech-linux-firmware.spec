%global debug_package %{nil}

%global _firmwarepath	/usr/lib/firmware
%define _binaries_in_noarch_packages_terminate_build 0

Name:		smech-linux-firmware
Version:	20261124
Release:	1%{?dist}
Summary:	Firmware files used by the Linux kernel
License:	GPL-1.0-or-later AND GPL-2.0-or-later AND MIT AND LicenseRef-Fedora-Firmware
URL:		http://www.kernel.org/
BuildArch:	noarch

Source0:	https://www.kernel.org/pub/linux/kernel/firmware/linux-firmware-%{version}.tar.xz

BuildRequires:	make
BuildRequires:	git-core
BuildRequires:	python3
%if %{undefined rhel}
BuildRequires:	parallel
# Not required but de-dupes FW so reduces size
BuildRequires:	rdfind
%endif

# SmechOS: one package with all of the firmware, so that a system works on whatever hardware it meets
Requires:	alsa-sof-firmware
Requires:	alsa-firmware
Requires:	(microcode_ctl if filesystem(x86-64))

%description
All of the firmware in linux-firmware, in one package.

%package -n linux-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n linux-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n linux-firmware-whence
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n linux-firmware-whence
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n amd-gpu-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n amd-gpu-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n intel-gpu-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n intel-gpu-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n intel-npu-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n intel-npu-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n nvidia-gpu-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n nvidia-gpu-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n amd-ucode-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n amd-ucode-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n atheros-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n atheros-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n brcmfmac-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n brcmfmac-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n iwlegacy-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n iwlegacy-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n iwlwifi-dvm-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n iwlwifi-dvm-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n iwlwifi-mvm-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n iwlwifi-mvm-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n iwlwifi-mld-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n iwlwifi-mld-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n iwlbluetooth-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n iwlbluetooth-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n libertas-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n libertas-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n mt7xxx-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n mt7xxx-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n nxpwireless-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n nxpwireless-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n realtek-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n realtek-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n qcom-wwan-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n qcom-wwan-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n tiwilink-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n tiwilink-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n liquidio-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n liquidio-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n mlxsw_spectrum-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n mlxsw_spectrum-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n mrvlprestera-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n mrvlprestera-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n netronome-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n netronome-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n qcom-accel-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n qcom-accel-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n qed-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n qed-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n mediatek-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n mediatek-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n qcom-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n qcom-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n intel-vsc-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n intel-vsc-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n cirrus-audio-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n cirrus-audio-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n intel-audio-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n intel-audio-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%package -n dvb-firmware
Summary: Metapackage for smech-linux-firmware
Requires: smech-linux-firmware = %{version}-%{release}
%description -n dvb-firmware
Fedora's name for part of smech-linux-firmware; installs all of it.

%prep
%autosetup -S git -p1 -n linux-firmware-%{version}

%build

%install
install -dm 0755 %{buildroot}/%{_firmwarepath}/updates

%make_build DESTDIR=%{buildroot}/ FIRMWAREDIR=%{_firmwarepath} install-xz
%if %{undefined rhel}
%make_build DESTDIR=%{buildroot}/ FIRMWAREDIR=%{_firmwarepath} dedup
%endif

#Cleanup files we don't want to ship
pushd %{buildroot}/%{_firmwarepath}
# Remove firmware shipped in separate packages already
# Perhaps these should be built as subpackages of linux-firmware?
rm -rf ess korg sb16 yamaha

# Remove firmware for Creative CA0132 HD as it's in alsa-firmware
rm -f ctefx.bin* ctspeq.bin*

# Remove source files we don't need to install
rm -rf carl9170fw
rm -rf cis/{src,Makefile}
rm -f atusb/ChangeLog
rm -f av7110/{Boot.S,Makefile}
rm -f dsp56k/{bootstrap.asm,concat-bootstrap.pl,Makefile}
rm -f iscis/{*.c,*.h,README,Makefile}
rm -f keyspan_pda/{keyspan_pda.S,xircom_pgs.S,Makefile}
rm -f usbdux/*dux */*.asm

# No need to install old firmware versions where we also provide newer versions
# which are preferred and support the same (or more) hardware
rm -f libertas/sd8686_v8*
rm -f libertas/usb8388_v5.bin*

# Remove superfluous infra files
rm -f check_whence.py Makefile README
popd

# SmechOS: every file goes into this one package
FILEDIR=`pwd`
pushd %{buildroot}/%{_firmwarepath}
find . \! -type d | sed -e 's:^./:/usr/lib/firmware/:' -e 's/^/"/;s/$/"/' > $FILEDIR/all.files
find . -type d | sed -e '/^\.$/d' -e 's:^./:%%dir /usr/lib/firmware/:' >> $FILEDIR/all.files
popd

# temporary workaround for directory->symlink changes/migration
%pretrans -p <lua>
path = "/usr/lib/firmware/nvidia/ad103"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad104"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad106"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end
path = "/usr/lib/firmware/nvidia/ad107"
st = posix.stat(path)
if st and st.type == "directory" then
  status = os.rename(path, path .. ".rpmmoved")
  if not status then
    suffix = 0
    while not status do
      suffix = suffix + 1
      status = os.rename(path .. ".rpmmoved", path .. ".rpmmoved." .. suffix)
    end
    os.rename(path, path .. ".rpmmoved")
  end
end


%files -f all.files
%license LICENSE WHENCE LICENSES/*
%dir %{_firmwarepath}

%files -n linux-firmware
%files -n linux-firmware-whence
%files -n amd-gpu-firmware
%files -n intel-gpu-firmware
%files -n intel-npu-firmware
%files -n nvidia-gpu-firmware
%files -n amd-ucode-firmware
%files -n atheros-firmware
%files -n brcmfmac-firmware
%files -n iwlegacy-firmware
%files -n iwlwifi-dvm-firmware
%files -n iwlwifi-mvm-firmware
%files -n iwlwifi-mld-firmware
%files -n iwlbluetooth-firmware
%files -n libertas-firmware
%files -n mt7xxx-firmware
%files -n nxpwireless-firmware
%files -n realtek-firmware
%files -n qcom-wwan-firmware
%files -n tiwilink-firmware
%files -n liquidio-firmware
%files -n mlxsw_spectrum-firmware
%files -n mrvlprestera-firmware
%files -n netronome-firmware
%files -n qcom-accel-firmware
%files -n qed-firmware
%files -n mediatek-firmware
%files -n qcom-firmware
%files -n intel-vsc-firmware
%files -n cirrus-audio-firmware
%files -n intel-audio-firmware
%files -n dvb-firmware

%changelog
* Tue Nov 24 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20261124-1
- Update to 20261124
- morsemicro: add 2.2.3 firmware for mm8108
- cirrus: Add firmware for Cirrus CS35L57/CS42L45 SDCA codec for some Lenovo laptops
- intel: Update ibt-00a0-01a1-pci.ddc for BE211 - Whale Peak2 (WhP2)
- qcom: update ADSP firmware for sm8750 platform
- qcom: update ADSP, CDSP firmware for eliza platform
- qcom: update CDSP/qdsp6sw/LPAICP firmware for shikra platform
- qcom: add SOCCP firmware for glymur platform
- xe: Update NVL GSC to v108.0.0.1242
- cirrus: cs35l57: Add firmware for Cirrus Amps for some Dell products
- cirrus: cs42l45: Update CS42L45 SDCA codec firmware for Dell laptops
- intel_vpu: Add NPU60xx firmware and update NPU37xx/40xx/50xx firmware
- i915: Xe3p_LPD DMC v2.44
- Update firmware for Intel BlazarI/BlazarU/BlazariFmp/BlazaruFmpArl/BlazaruHrpGfp core
- Update firmware for Intel Magnetar/Solar/Scorpius/Scorpius2/ScorpiusGfp core
- Bluetooth: btusb: Update Qualcomm WCN685x 2.0 firmware to 2.0.0-00634
- Bluetooth: btusb: Update Qualcomm QCC2072 firmware to ORNE.1.1.0.c1-00038
- amd_pmf: Update AMD PMF TA Firmware for 1AH_M80H
- intel/ish: Link HP Panther Lake ISH firmware for ZBook 8 G2i 14
- amdgpu: Add compatibility links for GC 11.7.0/11.7.1 IMU firmware
- amdgpu: add various alternate-signed firmware
- amdgpu: add various firmware
- amdgpu: update pre-production firmware
- amdgpu: DMCUB updates for various ASICs
- brcm: add AP6356S NVRAM link for graperain g3568-v2
- aic: Add AIC8800D80N Wi-Fi firmware and user configurations
- Add firmware for awinic AW88399 SmartK AMP
- cirrus: cs35l54: Add firmware for Cirrus Amps for an HP laptop
- cirrus: cs35l57: Add firmware for Cirrus Amps for an ASUS laptop
- whence: add missing links for cs35l56 firmware files
- qca: QCA61x4 USB: Link 00000201 firmware to the 00000200 files
- xe: Add GuC 70.83.0 for CRI and NVL-P
- xe: Update GUC to v70.83.0 for DG2, MTL, LNL, BMG, PTL, NVL-S/U/H
- i915: Update GUC to v70.83.0 for DG2, MTL
- i915: Update GUC to v70.49.5 for TGL, ADL-P, DG1
- Rename multiple amdgpu files to have _p suffix
- qcom: add SOCCP firmware for nord platform
- qca: QCA61x4 USB: Replace duplicate NVM files with links
- qca: QCC2072: Replace duplicate firmware files with links
- QCA: Update Bluetooth firmware for QCC2072 UART interface: 1.1.0-00355 to 1.1.0-00391
- rtw89: 8852bt: update fw to v0.29.122.3
- rtw89: 8852b: update fw to v0.29.29.19
- iwlwifi: add Bz/Fm/Hr/Gf /cc/Qu/QuZ/Bz/Sc FW for core24.90-60 release
- iwlwifi: update ty/So/Ma firmwares for core24.90-60 release
- amd_pmf: Add AMD PMF TA Firmware v4 for 1AH_M80H
- amd-sof: Add ACP 7.F SOF topology for RT721
- amd-sof: Add ACP 7.F SOF firmware/topologies
- cirrus: cs35l63: Firmware for Lenovo laptops with SSID 2369 and 236a
- cirrus: cs35l57/cs42l45: Add CS42L45 SDCA/CS35L57 codec firmware for Lenovo laptops
- cirrus: cs35l56/cs42l45: Update CS42L49 SDCA/CS35L56 codec firmware for Dell laptops
- WHENCE: Link the Raspberry Pi 5B revD
- Bluetooth: btusb: Add firmware for Qualcomm multi-subsystem QCC2072
- cirrus: cs35l63/cs42l45: Add CS42L45 SDCA/CS35L63 codec firmware for Dell laptops
- mediatek: mt8188: update SCP firmware to v2.0.30090
- Update HPASS firmware for Qualcomm nord platform.
- qcom: add QUPv3 firmware for eliza
- realtek: rt1321: Add patch firmware of MCU for VA2
- iwlwifi: add Sc2/Wh FW for core24.70-99 release
- iwlwifi: add Sc2/Wh FW for core24.80-41 release
- iwlwifi: update Sc/Wh FW for core102
- qcom: Update the ThinkPad T14s G6 CDSP
- Add Dell ISH firmware 582.7822.0 for Intel Nova Lake-H systems.
- Update firmware file for Intel Scorpius2 core
- intel-ipu6: Add firmware binary for IPU8
- intel-ipu6: Support IPU 7 and later as well
- rtw89: 8852c: update fw to v0.27.138.1
- ath11k: QCA2066 hw2.1@nfa725: add to WLAN.HSP.1.1.c6-00302-QCAHSPSWPL_V1_V2_SILICONZ_LITE-1
- ath11k: QCA2066 hw2.1: update board-2.bin
- qcom: vpu: Update video firmware binary for Kaanapali
- amdgpu: DMCUB updates for various ASICs
- mediatek MT7922: update bluetooth firmware to 20261027203403
- update firmware for MT7922 WiFi device
- qcom: update Rubik Pi 3 ADSP firmware
- xe: Add GSC 108.0.0.1211 for NVL
- wilc1000: update WILC1000/WILC3000 firmware to v16.5.2
- copy-firmware: allow partial installations
- amdgpu: DMCUB updates for DCN42
- nxpwifi: add firmware for IW610 WiFi device
- QCA: Update Bluetooth QCA2066 firmware to 2.1.0-00680
- WHENCE: fix version string for QCA2066 firmware
- ath10k: WCN3990: hw1.0: update shikra/wlanmdsp.mbn to WLAN.HL.3.3.7.c5-00226
- qcom: sync audioreach firmwares from v1.0.5 build
- qcom: Add gpu firmwares for Nord chipset
- contrib: detect the Bluetooth firmware format by its path
- qcom:x1e80100: Support for Lenovo Yoga Slim7 Snapdragon platform CDSP
- mediatek MT7925: update bluetooth firmware to 20261016233221
- update firmware for MT7925 WiFi device

* Mon Oct 19 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20261019-1
- Update to 20261019
- rockchip: add PCIe3 PHY firmware for snps-pcie3
- Update ADSP firmware for Qualcomm qcs615 platform.
- Revert "amdgpu: update GC 11.0.0 firmware"
- amdgpu: a LOT of updates for various ASICs
- amdgpu: DMCUB updates for various ASICs
- rtw89: init board_elm.bin with stuffs for board ID 1
- rtw89: 8922d: update fw 0.35.119.3 with format suffix -1
- rtw89: 8922d: update fw 0.35.115.2
- wfx: update to firmware 3.18
- nvidia: Update and add missing firmware files for Tegra SoCs
- qcom:Update qdsp6sw firmware for shikra platform
- aic: Add AIC8800D80 Bluetooth and Wi-Fi firmware
- qcom: update HPASS firmware for nord platform
- amdgpu: DMCUB updates for various ASICs
- amdgpu: update gc 11.0.1 and 11.0.4 firmware
- qcom: update LPAICP firmware for shikra platform
- ath12k: WCN7850 hw2.0: update board-2.bin
- panthor: Add initial firmware for Architecture 14.8 Arm Mali GPU
- qcom: update ADSP firmware for glymur platform
- cirrus: cs35l41: Add firmware and tuning for Lenovo Thinkbook laptops
- cirrus: cs35l63: Add firmware for Cirrus CS35L63 for various Dell laptops
- cirrus: cs42l45: Add CS42L49 SDCA codec firmware for Dell laptops
- qcom: fix qcs8300 gpdspr.jsn symlink target
- qcom: update ADSP firmware for x1e80100 platform
- Update firmware for Intel Solar/Magnetar/Blazar*/Scorpius/ScorpiusGfp core
- cirrus: cs35l57 cs35l63: Add firmware for some Dell laptops
- WHENCE: add SPDX license references for non-standard license texts
- WHENCE: add initial SPDX identifiers
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for a Dell laptop
- cirrus: cs35l41: Add support for Lenovo Yoga Slim 7 Carbon 14ACN6
- Add ISH firmware files for Intel Nova Lake-H/S platforms
- qcom: add ADSP firmware for eliza platform
- qcom: update ADSP firmware for hawi platform
- QCA: Add QCA2066 Bluetooth firmware hpnv21g.30c
- QCA: Update Bluetooth QCA2066 firmware to 2.1.0-00653
- Revert "qcom: update ADSP firmware for qcs615 platform"
- qcom: Add gpu firmwares for Hawi and Maili chipsets
- qcom: update Rubik Pi 3 ADSP firmware
- cirrus: cs35l56: Correct firmware instances for 103c8c52 and 103c8c53
- qcom: vpu: add Gen2 firmware binary for Hawi/Maili
- Update AMD cpu microcode
- iwlwifi: add Bz/Sc FW for core24.80-41 release
- iwlwifi: Update Bz/Fm firmware for core24.80-41 release
- iwlwifi: Add Hr/Gf firmware for core24.80-41 release
- iwlwifi: update ty/So/Ma firmwares for core24.80-41 release
- iwlwifi: Add cc/Qu/QuZ firmwares for core24.80-41 release
- mwifiex: add IW416 firmware
- ath12k: WCN7850 hw2.0: update board-2.bin
- ath12k: QCC2072 hw1.0: update board-2.bin
- ci: add Qualcomm firmware version diff MR comment job
- qcom: sdx61: add missing firmware version
- qcom: sdx35: add missing firmware version
- qcom: aic100: add missing firmware versions
- qcom: qdu100: add missing firmware versions
- qcom: sdm845: add missing modem firmware version
- qcom: x1e80100: add missing Dell XPS 13 9345 DSP versions
- qcom: add missing Adreno ZAP shader versions
- qcom: use the WHENCE version format for the x1e80100 video firmware
- qca: separate the WCN685x uart firmware revisions
- qca: group the QCA61x4 USB firmware files
- qca: drop duplicate version lines
- qca: fix the version of the QCA6698 Bluetooth firmware
- qca: fix the version of the WCN785x USB firmware
- qcom: fix the version of the a660 GMU firmware
- qcom: fix the version of the Eliza SQE microcode
- qcom: fix the version of the QCS615 ZAP shader
- qcom/shikra: link WiFi firmware from the ath10k subdir
- Revert "amdgpu: update GC 11.0.0 firmware"
- Revert "amdgpu: update GC 11.0.0 firmware"
- amdgpu: DMCUB updates for various ASICs
- intel: Update ibt-00a0-01a1-pci.ddc for BE211 - Whale Peak2 (WhP2)
- ath11k: WCN6855 hw2.0: update board-2.bin
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- qcom: add CDSP firmware for hawi platform
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- cirrus: cs35l63: Add Cirrus CS35L63 firmware mappings for some Dell laptops
- QCA: Update Bluetooth firmware for QCC2072 UART interface: 1.1.0-00340 to 1.1.0-00355

* Wed Sep 16 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260916-1
- Update to 20260916
- Update to license field for current redist license string
- Split out Intel VPU firmware
- A lot of AMDGPU reverts/partial revert and updates
- qcom: add ADSP firmware for maili platform
- intel_vpu: Update NPU firmware
- rtl_nic: add firmware rtl8261d.bin for RTL8261d
- qcom: vpu: add Gen2 firmware binary for sc8280xp
- qcom/sdm845: Let SHIFT6mq use the provided Wi-Fi firmware
- WHENCE: add missing symlink for TaiqiCat (TQC) A01
- ath10k: WCN3990: hw1.0: add shikra firmware files
- cirrus: cs35l57: Add firmware for Cirrus Amps for a Lenovo laptop

* Sat Sep 12 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260910-2
- Split out Intel Bluetooth into subpackage
- Fix location of Intel Xe GPU firmware

* Thu Sep 10 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260910-1
- Update to 20260910
- cirrus: cs35l56: Update firmware for Cirrus Amps for some HP laptops
- qcom: Update ADSP firmware for sa8775p platform
- cs35l56: Add non-spkid firmware names for Thinkbook 16P Gen6 (17AA3921)
- QCA: Add Bluetooth firmware for WCN7750 on Maili platform
- qcom: point qcs8300 firmawre to sa8775p instance
- qcom: update ADSP firmware for qcs615 platform
- qcom: Add ADSP firmware for sc8280xp-radxa-dragon-q8b
- qcom: vpu: Update video firmware binary for Glymur
- qcom: sdm845: Add GPU firmware for SHIFT6mq
- qcom: Update ADSP firmware for QCM6490 platform
- amdgpu: DMCUB updates for various ASICs
- cirrus: Version and cleanup of SDCA FW files
- cirrus: cs35l41: Add Firmware for ASUS Zenbook Laptop using CS35L41 HDA
- QCA: Add Bluetooth firmware hmtnv20.b201/b202 for WCN7850 on Nord platform
- ath12k: QCC2072 hw1.0: update to WLAN.COL.1.0.c2-00277-QCACOLSWPL_V1_TO_SILICONZ-1
- [cypress]: Update firmware for cyfmac43455 SDIO
- QCA: Update Bluetooth QCA6698 firmware to 2.1.2-00079
- amdgpu: DMCUB updates for various ASICs
- amdgpu: add VCN 5.3.0 firmware
- qcom: update CDSP firmware for x1e80100 platform
- qcom: add QUPv3/HPASS/NSP firmware for nord
- Update firmware file for Intel BlazarIW/BlazarU/Scorpius core
- qcom/sa8775p: update signature on cdsp1 firmware
- cirrus: cs35l54: Add Cirrus CS35L54 firmware mappings for an HP laptop
- Upload firmware for tas2573 stereo
- intel: avs: Add AudioDSP base firmware for LKF platforms
- intel: avs: Update AudioDSP firmware for APL-based platforms
- intel: avs: Update AudioDSP firmware for SKL-based platforms
- intel: catpt: Update AudioDSP firmware for BDW platforms
- mediatek MT7925: update bluetooth firmware to 20260813113236
- update firmware for MT7925 WiFi device
- copy-firmware: Do not fail without GNU parallel
- QCA: Update Bluetooth WCN3988 firmware 2.1.5.c5-00042 to 2.1.5.c5-00060
- amdgpu: add a number of new firmwares
- amdgpu: DMCUB update for DCN314
- qca: Update Bluetooth QCC2072 UART interface firmware from 1.1.0-00295 to 1.1.0-00340
- iwlwifi: add Hr/Gf/Bz/Sc FW for core24.70-49 release
- iwlwifi: update cc/Qu/QuZ/ty/So/Ma firmwares for core24.70-49 release
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Samsung laptops
- cirrus: cs42l45: Add new SSIDs for Dell laptops
- cirrus: cs35l56: Add firmware for Cirrus Amps for an ASUS laptop
- cirrus: cs35l56: Add Cirrus CS35L56 firmware mappings for some Dell laptops
- WHENCE: Move qcom qcdxkmsuc8[23]80.mbn firmwares to Adreno section
- WHENCE: Separate qcom SoC remoteproc firmwares
- amdgpu: DMCUB updates for various ASICs
- Revert "amdgpu: update GC 10.3.6 firmware"
- qcom: add CDSP firmware for eliza platform
- qcom: vpu: add Gen2 firmware binary for Eliza
- ath12k: QCC2072 hw1.0: update to WLAN.COL.1.0.c2-00228-QCACOLSWPL_V1_TO_SILICON-1
- cirrus: cs35l63: Add Cirrus CS35L63 firmware mappings for some Dell laptops

* Fri Aug 14 2026 Stephen Gallagher <sgallagh@redhat.com> - 20260810-2
- Allow building on systems lacking 'parallel`, such as Fedora ELN

* Tue Aug 11 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260810-1
- Update to 20260810
- amdgpu: numerous firmware updates
- update firmware for MT7922 WiFi device
- morsemicro: add firmware for mm8108 support
- ath10k: WCN3990 hw1.0: update board-2.bin
- Update firmware for an8811hb 2.5G ethernet phy
- xe: Update GUC to v70.72.1 for BMG, LNL, PTL, NVL-S
- mediatek MT7922: update bluetooth firmware to 20260724143815
- airoha: update AN7583 NPU firmwares to version 0.5
- qcom: Add gpu firmwares for Eliza chipset
- cirrus: cs35l57: Add firmware for Cirrus Amps for some Samsung laptops
- rtw89: 8922d: add fw 0.35.113.2
- qcom: venus-5.4: fix vp9 decoder assertion failure
- qla2xxx: Add ql2900_fw.bin firmware for 29xx adapters
- qcom: Update qdsp6sw firmware for shikra platform
- amdgpu: DMCUB updates for various ASICs
- intel_vpu: Update NPU firmware
- qcom: Update DSP firmware for qcs8300 platform
- tas2783: Add firmware for new soundwire devices
- rtw88: add firmware v41.0.0 for RTL8723B
- Update AMD cpu microcode
- Add firmware file for Intel BlazarIW
- Update firmware file for Intel BlazarI/BlazarU/Scorpius core
- amdgpu: DMCUB updates for various ASICs
- qcom: add ADSP firmware for hawi platform
- powervr: add firmware for Imagination Technologies BXM-4-64 GPU
- qcom: Update DSP firmware for sa8775p platform
- xe: Release GuC firmware for NVL-S
- cirrus: cs35l56: Update firmware for the ASUS UX5406SA
- qcom: vpu: add Gen2 firmware binary for Purwa
- cirrus: cs42l45: Update CS42L45 SDCA codec firmware for Dell laptops
- QCA: Add Bluetooth firmware for WCN6855 ROM 1.0
- iwlwifi: add Bz/Sc/Hr/Gf FW for core24.60-33 release
- iwlwifi: update ty/So/Ma/cc/Qu/QuZ firmwares for core24.60-33 release
- cirrus: cs35l56: Add firmware for Cirrus Amps for a few Dell laptops
- ueagle-atm: sadly drop unlicensed files
- qcom: sync audioreach firmwares from v1.0.4 build
- QCA: Update Bluetooth QCA6698 firmware to 2.1.2-00072
- amdgpu: DMCUB updates for various ASICs
- tas2781: Add firmware for new HP projects
- rtw89: 8852a: add TX power track R34
- Update AMD SEV firmware

* Tue Jun 23 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260622-1
- Update to 20260622
- Update LICENSE locations
- Move Intel XE firmware to intel-gpu subpackage
- nxp: add firmware for IW61x WiFi device
- mediatek MT7922: update bluetooth firmware to 20260605203811
- mediatek MT7925: update bluetooth firmware to 20260605184935
- update firmware for MT7922/MT7925 WiFi device
- amdgpu: DMCUB updates for various ASICs
- qcom: add LPAICP/qdsp6sw firmware for shikra platform
- update firmware for MT7986/MT7981/MT7996/MT7992/MT7990
- qcom: Update ADSP firmware for Kaanapali platform
- qcom: update CDSP/ADSP firmware for glymur platform
- QCA: Add bluetooth firmware nvm files for USI/NFA725B
- Add firmware file for Intel BlazarIW
- Update firmware file for Intel BlazarI/BlazarU/Scorpius core
- qcom: update ADSP firmware for qcs615 platform
- cirrus: cs42l45: Update CS42L45 SDCA codec firmware for Dell laptops
- rtl_bt: Update RTL8852A BT USB firmware to 0x244F_91B6
- realtek: rt1321: Update the patch code to v1.10
- amdgpu: DMCUB updates for various ASICs
- QCA: Update Bluetooth WCN3950 firmware 1.3.0-00108 to 1.3.0-00184
- qcom: update CDSP firmware for shikra platform
- qcom: Update ADSP firmware for Glymur platform
- Remove a number of firmwares with unknown licenses
- LICENSES: update GPL-2.0 text and references
- LICENSES: rename GPL-3 to GPL-3.0-only
- LICENSES: rename Apache-2 to Apache-2.0
- Move firmware licenses to a LICENSES/ directory
- qcom: update ADSP firmware for sm8750 platform
- QCA: Update Bluetooth WCN6856 firmware 2.1.0-00666 to 2.1.0-00669
- qcom: Update DSP firmware for sa8775p/qcs8300 platform
- amdgpu: Update DMCUB fw for DCN314
- amdgpu: revert yellow carp/vangogh/sienna cichlid/navy flounder/dimgrey cavefish/beige_goby VCN firmware
- qcom: update CDSP firmware for x1e80100 platform
- cirrus: cs35l56: Add firmware for Cirrus Amps for a Dell laptop
- Add RCA firmware files for tas257x projects
- intel_vpu: Update NPU firmware
- cirrus: cs35l63: Add Cirrus CS35L63 firmware mappings for various Dell laptops
- cirrus: cs35l56: Add/Update firmware for Cirrus Amps for a couple of Lenovo laptops
- QCA: Add BCS calibration binary for QCC2072
- QCA: Update Bluetooth firmware for QCC2072 UART interface
- amdgpu: DMCUB updates for various ASICs
- rtl_nic: add firmware rtl8261c.bin for RTL8261c
- cirrus: cs35l56: Add Cirrus CS35L56 firmware mappings for two Dell laptops
- i915: Xe3LPD DMC v2.36/Xe3LPD_3002 DMC v2.31/Xe3p_LPD DMC v2.37
- cirrus: cs35l56: Add firmware for Cirrus Amps for some Lenovo laptops
- cirrus: cs42l45: Add/Update CS42L45 SDCA codec firmware for Lenovo laptops
- qcom: Add gpu firmwares for Shikra chipset
- cirrus: cs35l56: Update firmware for Cirrus Amps for some Dell laptops
- rtw89: 8852b: update fw to v0.29.29.18
- rtw89: 8852bt: update fw to v0.29.122.2
- amdgpu: Update gc 11.0.1 microcode

* Tue May 19 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260519-1
- Update to 20260519
- ASoC: tas2783: Add Firmware files for tas2783A projects
- add firmware for MT7927 WiFi device
- Add HP ISH firmware for Intel Panther Lake systems
- ti: Add PCM6240 firmware with multiple audio profiles support
- qcom: add CDSP firmware for shikra platform
- amdgpu: updates for various ASICs
- qcom: update ADSP firmware for x1e80100 platform
- qcom: Add cdsp1r.jsn for sa8775p platform
- Add firmware for Lontium LT9611C
- xe: Update GUC to v70.65.0 for LNL, BMG, PTL
- rtl_bt: Add missing rtl8761a_config.bin for RTL8761AU
- Add Dell ISH firmware 581.7783.0 for Intel Panther Lake systems.
- qcom: update ADSP firmware for x1e80100 platform
- linux-firmware:Add firmware for Lontium LT7911EXC bridge
- qcom/x1e80100/dell: mark that qcom/NOTICE.txt is applicable too
- qcom: Update CDSP firmware for Kaanapali platform
- qcom: vpu: add Gen2 firmware binary for Agatti
- amdgpu: DMCUB updates for various ASICs
- Add firmware file for Intel BlazarIGfp2/BlazarIW/ScorpiusGfp2
- Update firmware file for Intel BlazarI/BlazarU/BlazarU-HrPGfP/Scorpius core
- qcom: Update ADSP firmware for Glymur platform
- mediatek MT7925: update bluetooth firmware to 20260414153243
- update firmware for MT7925 WiFi device
- Revert "Update firmware file for Intel Quasar core"
- qcom: Add gpdspr.jsn for qcs8300 platform
- ath12k: QCC2072 hw1.0: add to WLAN.COL.1.0.c2-00074-QCACOLSWPL_V1_TO_SILICONZ-1
- ath12k: QCC2072 hw1.0: add board-2.bin
- ath12k: IPQ5424 hw1.0: add to WLAN.WBE.1.6-01275-QCAHKSWPL_SILICONZ-1
- ath12k: IPQ5424 hw1.0: add board-2.bin
- qcom: Update ADSP firmware for Kaanapali platform
- cirrus: cs35l56: Add firmware for Cirrus Amps for some Lenovo laptops (17aa235c 17aa235d)
- QCA: Update Bluetooth WCN6856 firmware 2.1.0-00665 to 2.1.0-00666
- amdgpu: DMCUB updates for DCN36
- Update AMD cpu microcode
- powervr: update Imagination Rogue firmware images
- qcom: Update ADSP firmware for Kaanapali platform
- i915: Xe3LPD DMC v2.34
- i915: Xe3LPD_3002 DMC v2.29
- qcom: Update ADSP firmware for QCM6490 platform
- firmware/amdgpu: Update DMCUB fw to Release 0.1.55.0
- mediatek: vpu: drop old sym link

* Sat Apr 11 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260410-1
- Update to 20260410
- amdgpu: Revert Yellow Carp DMUB fw to 0x4000045
- qcom: sync audioreach firmwares from v1.0.3 build
- intel_vpu: Update NPU firmware
- Revert "rtl_bt: Update RTL8822C BT USB and UART firmware to 0x0673"
- nvidia: add acr/bl symlink for booting GSP-RM on GA100
- qcom: add QUPv3 firmware for shikra
- xe: Update GUC to v70.60.0 for LNL, BMG, PTL
- qcom: update ADSP firmware for sm8750 platform
- qcom: update CDSP firmware for glymur platform
- cirrus: cs35l41: Add support for new HP laptops
- cirrus: cs35l41: Add support for new ASUS laptops
- cirrus: cs35l41: Add support for ASUS GZ302EAC and add 15.5dB bincfg
- qcom: vpu: add video firmware for SM8450
- cirrus: cs35l56: Add firmware for Cirrus Amps for some ASUS laptops
- cirrus: cs35l56: Add firmware for Cirrus Amps for some Lenovo laptops
- iwlwifi: add Bz/Sc/Hr/Gf FW for core103-40 release
- iwlwifi: update ty/So/Ma firmwares for core103-40 release
- amdgpu: DMCUB updates for various ASICs
- xe: Update PTL GSC to v105.0.2.1397
- add firmware for Moxa mux50u devices
- rtl_bt: Update RTL8852B BT USB FW to 0x127C_FD78
- ath11k: WCN6855 hw2.0@nfa765: update to WLAN.HSP.1.1-04866.5-QCAHSPSWPL_V1_V2_SILICONZ_IOE-1
- ath11k: QCA6698AQ hw2.1: update to WLAN.HSP.1.1-04866.5-QCAHSPSWPL_V1_V2_SILICONZ_IOE-1
- update firmware for qat_4xxx/qat_402xx/qat_420xx devices
- update firmware for an8811hb 2.5G ethernet phy
- qcom: Add FW blobs for DELL XPS13 9345
- amdgpu: DMCUB updates for various ASICs
- cirrus: cs35l63: Update firmware for Cirrus Amps for some Dell laptops
- cirrus: cs35l63: Fix Cirrus Amp firmware links for some Dell laptops
- Add firmware file for Intel BlazarIW/BlazarIGfp2
- iwlwifi: add Bz/Wh FW for core102-56 release
- ath12k: WCN7850 hw2.0: update to WLAN.HMT.1.1.c7-00108-QCAHMTSWPL_V1.0_V2.0_SILICONZ_UPSTREAM-3
- mediatek MT7921: update bluetooth firmware to 20260224111243
- mediatek MT7920: update bluetooth firmware to 20260224111231
- Add LENOVO ISH firmware v5.8.1.7720 for X1 Carbon (Gen 14) and X1 2-in-1 (Gen 11)
- Add ISH firmware file for Intel Wildcat Lake platform
- Update firmware for MT7920/MT7921 WiFi device
- Intel Bluetooth: Update firmware file for Intel Bluetooth AX201
- Add firmware file for Intel ScorpiusGfp2 core
- iwlwifi: Update firmware file for Intel Quasar/Scorpius/BlazarIGfP/BlazarI/BlazarU-HrPGfP/BlazarU core
- intel_vpu: Update NPU firmware
- amdgpu: DMCUB updates for various ASICs
- qcom: add QUPv3 firmware for QCS615 platform
- Add LENOVO ISH firmware v5.8.0.7720 for X9-15 2025

* Tue Mar 10 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260309-1
- Update to 20260309
- mediatek MT7922: update bluetooth firmware to 20260224103448
- update firmware for MT7922 WiFi device
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- cirrus: cs35l63: Add firmware for Cirrus CS35L63 for various Dell laptops
- Remove duplicate fw and Rename Lenovo ISH LNLM firmware files accordingly
- amdgpu: updates for various GPUs/ASICs
- Add firmware file for Intel BlazarIGfp2 core
- QCA: Update Bluetooth QCA6698 firmware to 2.1.2-00069
- qcom: Update CDSP firmware for QCM6490 platform
- add firmware for Lontium LT8713SX DP hub
- qcom: sync audioreach firmwares from v1.0.2 build
- qcom: update ADSP, CDSP firmware for sm8750  platform
- qcom: update ADSP dtb.mbn for glymur platform
- qca: Update Bluetooth WCN6750 1.1.3-00105 firmware to 1.1.3-00106
- QCA: Update Bluetooth WCN6856 firmware 2.1.0-00659 to 2.1.0-00665
- Renaming the file back for HP EliteBook X Flip G1i
- amdnpu: Restore old NPU firmware for compatibility
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- lenovo: remove obsolete ish_lnlm_53c4ffad_2a17559f.bin firmware
- update firmware for MT7902 BT device
- update firmware for MT7902 WiFi device

* Sun Feb 22 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260221-1
- Update to 20260221
- qcom: vpu: fix SC7280 VPU Gen2 firmware and add compatibility symlink
- amdgpu: DMCUB updates for various ASICs
- qcom: Update DSP firmware for qcs8300 platform
- cirrus: cs35l41: Add Firmware for ASUS Zenbook Laptop using CS35L41 HDA
- qcom: Update DSP firmware for sa8775p platform
- rtw89: 8851b: add format-1 for fw v0.29.41.5 with fw elements
- rtw89: 8852a: add format-1 for fw v0.13.36.2 with fw elements
- rtw89: 8852bt: add regd and diag_mac and update txpwr to R09
- rtw89: 8852b: update txpwr element to R43
- rtw89: 8852b: add format-2 with v0.29.29.15 and fw elements
- Revert "rtw89: 8852b: update fw to v0.29.128.0 with format suffix -2"
- xe: Update GUC to v70.58.0 for LNL, BMG, PTL
- ath11k: WCN6855 hw2.0: update board-2.bin
- ath11k: QCA6390 hw2.0: update board-2.bin
- qcom: Add gpu firmwares for Glymur chipset
- qcom: vpu: add video firmware for Glymur
- qcom: add QUPv3 firmware for x1e80100 platform
- Bluetooth: Add symbolic links for Intel Solar JfP2/1, Solar, Pulsar, AX201 firmware variants
- ath10k: WCN3990 hw1.0: update board-2.bin
- qcom: add ADSP, CDSP firmware for glymur platform
- ASoC: tas2783: Add Firmware files for tas2783A
- Update firmware file for Intel Solar core
- mediatek MT7921: update bluetooth firmware to 20251223091725
- rtl_bt: Update RTL8822C BT USB and UART firmware to 0x0673
- ath12k: WCN7850 hw2.0: update board-2.bin
- ath12k: QCN9274 hw2.0: update to WLAN.WBE.1.6-01243-QCAHKSWPL_SILICONZ-1
- ath11k: WCN6855 hw2.0: update board-2.bin
- ath11k: QCA6698AQ hw2.1: update board-2.bin
- Add firmware for airoha-npu-7581 driver used for MT7990 offloading
- Add Dell ISH firmware for Intel panther lake systems
- update Aeonsemi AS21x1x firmware to 1.9.1
- rtl_nic: add firmware rtl8125cp-1 for RTL8125cp
- ice: update DDP LAG package to 1.3.2.0
- cirrus: cs35l56: Add WHENCE links for 17aa233c spkid0 firmware
- rtw89: 8922a: update REGD R73-R08, txpwr R46 and element of diag MAC
- rtw89: 8852c: update REGD R73-R60, txpwr R82 and element of diag MAC
- Update firmware for NPU PHX, STX and STX HALO
- qcom: Update ADSP and add CDSP firmware for qcs6490-radxa-dragon-q6a
- qcom: Remove ADSP SensorPD json for Radxa Dragon Q6A
- intel/ish: Add Lenovo ISH firmware support for X1 and X9 systems
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Lenovo laptops
- cirrus: cs42l45: Add CS42L45 SDCA codec firmware for Dell laptops
- cirrus: cs35l57 cs35l63: Add firmware for Cirrus Amps for some Lenovo laptops
- cirrus: cs35l56 cs35l57: Add and update firmware for some Dell laptops
- Intel IPU7: Update firmware binary for Panther Lake
- update firmware for MT7921 WiFi device
- Add firmware file for Intel ScorpiusGfp2 core
- Update firmware file for Intel Scorpius/BlazarIGfP/BlazarI/BlazarU-HrPGfP/BlazarU core
- rtl_bt: Update RTL8852BT/RTL8852BE-VT BT USB FW to 0x06EB_C65F
- Add firmware for airoha-npu-7583 driver
- iwlwifi: add Bz/Sc, Hr/Gf FW for core102-56 release
- iwlwifi: update ty/So/Ma firmwares for core102-56 release
- xe: Add GSC 105.0.2.1301 for PTL
- mediatek: rename MT8188 SCP firmware
- qcom: Update DSP firmware for QCM6490 platform
- qcom: sync audioreach firmwares from v1.0.1 build

* Sun Jan 11 2026 Peter Robinson <pbrobinson@fedoraproject.org> - 20260110-1
- Update to 20260110
- update firmware for MT7925 WiFi device
- mediatek MT7925: update bluetooth firmware to 20260106153314
- mediatek MT7920: update bluetooth firmware to 20260105151350
- mediatek MT7922: update bluetooth firmware to 20260106153735
- update firmware for MT7922 WiFi device
- Mellanox: Add new mlxsw_spectrum firmware xx.2016.3900
- amdgpu: Update dcn314, dcn315 firmware to 0.1.42.0
- qcom: Update DSP firmware for sa8775 platform
- QCA: Add Bluetooth firmware for QCC2072 uart interface
- i915: Xe3p_LPD DMC v2.33
- qcom: Update DSP firmware for qcs8300 platform
- update firmware for MT7920 WiFi device
- qcom: Update aic100 firmware files
- qca: Update Bluetooth WCN6750 1.1.3-00100 firmware to 1.1.3-00105
- firmware: Revert kernel_boot.elf due to license compliance issue
- add firmware for an8811hb 2.5G ethernet phy
- i915: Xe3LPD_3002 DMC v2.28
- i915: Xe3LPD DMC v2.33
- intel_vpu: Add firmware for 50xx NPUs and update older ones
- Update AMD SEV firmware
- amdgpu: DMCUB updates for various ASICs
- qcom: venus-5.4: fix ELF segment alignment to 4 bytes
- mediatek MT7925: update bluetooth firmware to 20251210093205
- update firmware for MT7925 WiFi device
- rcar_gen4_pcie: add firmware for Renesas R-Car Gen4 PCIe controller
- qcom: Update CDSP firmware for qcm6490 platform
- rtl_bt: Update RTL8852BT/RTL8852BE-VT BT USB FW to 0x488C_DB55
- iwlwifi: Add firmware file for Intel Scorpius core
- rtw89: 8852b: update fw to v0.29.29.15
- cirrus: cs35l41: Update firmware and tuning for various HP laptops
- cirrus: cs35l41: Add support for new HP Clipper laptop
- qcom: drop compatibility a640_zap.mdt symlink
- qcom: add version for a530v3_gpmu.fw2
- xe: Update GUC to v70.55.3 for BMG, PTL
- iwlwifi: add Bz/Sc FW for core101-82 release
- iwlwifi: Add Sc/Gf firmware for core101-82 release
- iwlwifi: update ty/So/Ma firmwares for core101-82 release
- iwlwifi: update cc/Qu/QuZ firmwares for core101-82 release
- amdgpu: DMCUB updates for various ASICs
- qcom: Add firmwares for sm8150/sm8450/sm8550/sm8650/sm8750 GPUs
- ath10k: WCN3990 hw1.0: update board-2.bin
- ath10k: QCA9888 hw2.0: update board-2.bin
- ath10k: QCA4019 hw1.0: update board-2.bin
- cirrus: cs35l41: Add support for new HP laptops
- Revert "amdgpu: update GC 11.5.0 firmware"
- Update amd-ucode copyright information
- Update AMD cpu microcode
- Update firmware file for Intel Scorpius core
- Update firmware file for Intel BlazarIGfP core
- Update firmware file for Intel BlazarI core
- Update firmware file for Intel BlazarU-HrPGfP core
- Update firmware file for Intel BlazarU core
- ath11k: QCA6698AQ hw2.1: update to WLAN.HSP.1.1-04866-QCAHSPSWPL_V1_V2_SILICONZ_IOE-1
- ath11k: QCA2066 hw2.1: update board-2.bin
- qcom: update ADSP firmware for x1e80100 platform, change the license
- qcom: reorder ADSP, CDSP firmware entries for qcs8300 in WHENCE
- Reapply "amdgpu: update SMU 14.0.3 firmware"
- Revert "amdgpu: update SMU 14.0.3 firmware"
- Revert "amdgpu: update GC 10.3.6 firmware"
- Revert "amdgpu: update GC 11.5.1 firmware"
- update firmware for MT7925 WiFi device
- mediatek MT7925: update bluetooth firmware to 20251124093155
- intel_vpu: Update NPU firmware
- qcom: vpu: update video firmware binary for SM8250
- xe: Update GUC to v70.54.0 for BMG, PTL
