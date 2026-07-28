[app]

# --------------------------------------------------------------
# BASIC APP INFO -- edit these freely
# --------------------------------------------------------------
title = P2 SnS
package.name = p2sns
package.domain = com.milabeaute

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,csv,txt

version = 1.0

# --------------------------------------------------------------
# PYTHON / KIVY REQUIREMENTS
# Must match requirements.txt. sqlite3 is built into Python but is
# listed explicitly so python-for-android bundles it correctly.
# --------------------------------------------------------------
requirements = python3,kivy==2.3.0,kivymd==1.2.0,plyer,sqlite3,pillow

orientation = portrait
fullscreen = 0

# --------------------------------------------------------------
# ANDROID PERMISSIONS
# WRITE/READ_EXTERNAL_STORAGE -> needed to save the exported CSV.
# --------------------------------------------------------------
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# --------------------------------------------------------------
# ANDROID SDK/NDK / API LEVELS
# These are safe modern defaults; Buildozer will auto-download the
# matching SDK/NDK the first time it runs.
# --------------------------------------------------------------
android.api = 34
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

# Accepts the Android SDK license automatically during CI builds.
android.accept_sdk_license = True

# --------------------------------------------------------------
# ICON / SPLASH (optional)
# Uncomment and point these at real image files once you have the
# Mila Beaute logo assets ready (see assets/ folder).
# --------------------------------------------------------------
# icon.filename = %(source.dir)s/assets/icon.png
# presplash.filename = %(source.dir)s/assets/splash.png

[buildozer]
log_level = 2
warn_on_root = 1
