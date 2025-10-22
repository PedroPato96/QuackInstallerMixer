# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:\\Users\\techhelp\\AppData\\Local\\Temp\\tmp655twnx0\\run_install.py'],
    pathex=[],
    binaries=[],
    datas=[('//10.0.0.7/Data/Technology/__Softwares/_Básicos Formatação/Ninite AnyDesk Chrome Firefox Greenshot VLC WinRAR Installer.exe', '.'), ('//10.0.0.7/Data/Technology/__Softwares/_Básicos Formatação/AdbeRdr11010_en_US.exe', '.'), ('//10.0.0.7/Data/Technology/__Softwares/_Básicos Formatação/jre-8u211-windows-x64.exe', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='run_install',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
