[app]
title = My Pygame Game
package.name = mypygamegame
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,txt
version = 0.1

[android]
requirements = python3==3.11.15,hostpython3==3.11.15,cython==0.29.36,pygame
android.ndk = 25b
android.sdk = 31
android.api = 31
android.minapi = 21
# ГЛАВНОЕ ИСПРАВЛЕНИЕ: фиксируем версию build-tools, которая точно есть в репозитории Google
android.build_tools = 34.0.0
android.skip_update = False
p4a.source_dir = 
p4a.branch = master
android.arch = arm64-v8a
android.ndk_api = 21

[buildozer]
log_level = 2
warn_on_root = 1
