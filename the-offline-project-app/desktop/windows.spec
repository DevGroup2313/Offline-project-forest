# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
# -*- mode: python ; coding: utf-8 -*-
#
# The Offline Project for Windows, the folder build (dist\TheOfflineProject\) that the installer (windows.iss) puts in
# %LOCALAPPDATA%\Programs\The Offline Project. A folder, not one file: the site it carries is about 260 MB, and a single
# file would unpack all of it again at every start.

import os

from PyInstaller.utils.hooks import collect_all

if not os.path.isfile(os.path.join('site', 'index.html')):
    raise SystemExit('windows.spec: pack the site first (python ..\\pack_site.py ..\\.. site)')

extra_datas, extra_binaries, extra_hidden = [], [], []
for _pkg in ('webview', 'proxy_tools', 'bottle', 'clr_loader', 'pythonnet'):
    try:
        _d, _b, _h = collect_all(_pkg)
        extra_datas += _d
        extra_binaries += _b
        extra_hidden += _h
    except Exception as _e:
        print('offline project: nothing collected for %s (%s)' % (_pkg, _e))

a = Analysis(
    ['offline_app.py'],
    pathex=[],
    binaries=extra_binaries,
    datas=extra_datas + [('site', 'site'), ('the-offline-project.ico', '.')],
    hiddenimports=['webview.platforms.edgechromium', 'webview.platforms.winforms', 'clr'] + extra_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='TheOfflineProject', debug=False, bootloader_ignore_signals=False,
          strip=False, upx=False, console=False, disable_windowed_traceback=False, icon='the-offline-project.ico')
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, upx_exclude=[], name='TheOfflineProject')
