[app]
title = My Pygame Game
package.name = mypygamegame
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
orientation = portrait
requirements = python3,pygame
fullscreen = 0

[android]
android.api = 31
android.minapi = 21
android.sdk = 20
android.ndk = 25b
p4a.source_dir = ~/python-for-android
p4a.branch = master
android.arch = arm64-v8a
android.gradle_dependencies = androidx.core:core:1.10.1

[buildozer]
log_level = 2
warn_on_root = 1
