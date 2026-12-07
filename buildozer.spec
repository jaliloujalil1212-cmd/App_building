[app]

title = Crimson Eye
package.name = crimsoneye
package.domain = org.bdz
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_dirs = tests,bin,.github,app_builder,target_project
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 1
android.presplash_color = #040204
android.api = 33
android.minapi = 21
android.accept_sdk_license = True
android.archs = arm64-v8a
android.debug_signing = True
android.build_tools_version = 33.0.2

[buildozer]

log_level = 2
warn_on_root = 1
