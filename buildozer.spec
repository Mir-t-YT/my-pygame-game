[app]
title = My Game
package.name = mygame
package.domain = org.mirtyt
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,mp3,ogg
version = 0.1
requirements = python3==3.11.15,hostpython3==3.11.15,cython==0.29.36,pygame
orientation = landscape
fullscreen = 1
android.accept_sdk_license = True
android.api = 34
android.minapi = 24
android.archs = arm64-v8a


[android]
android.api = 31
android.minapi = 21
android.ndk = 25b
android.arch = arm64-v8a

[buildozer]
log_level = 2
