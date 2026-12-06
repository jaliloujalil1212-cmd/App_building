[app]

# (str) Title of your application
title = BDZ App Builder

# (str) Package name
package.name = bdzbuilder

# (str) Package domain (needed for android/ios packaging)
package.domain = org.bdz

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to exclude nothing)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to exclude nothing)
source.exclude_dirs = tests,bin,.github,app_builder,target_project

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 1.0

# (str) Application versioning (method 2)
# version.regex = __version__ = ['"](.*)['"]
# version.filename = %(source.dir)s/main.py

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy

# (str) Custom source folders for requirements
# requirements.source.kivy = ../../kivy

# (list) Garden requirements
#garden_requirements =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:PATH_TO_SERVICE

#
# OSX Specific
#

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (string) Presplash background color (for android presplash)
# Supported formats are: #RRGGBB #AARRGGBB or one of the following names:
# red, blue, green, black, white, gray, cyan, magenta, yellow, lightgray,
# darkgray, grey, lightgrey, darkgrey, aqua, fuchsia, lime, maroon, navy,
# olive, purple, silver, teal.
android.presplash_color = #070D17

# (string) presplash animation using Lottie format
#android.presplash_lottie = animations/lottiefile.json

# (str) Adaptive icon of the application (used if Android API level is 26+ requires)
#icon.adaptive_fg.filename = %(source.dir)s/data/icon_fg.png
#icon.adaptive_bg.filename = %(source.dir)s/data/icon_bg.png

# (list) Permissions
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 25b

# (int) Android NDK API to use. This is the minimum API your app will support, it should usually match android.minapi.
#android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically licensed.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically licensed.)
#android.sdk_path =

# (str) Android ANT directory (if empty, it will be automatically licensed.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android sdk
# This can be useful to turn off if you have an offline build environment
#android.skip_update = False

# (bool) If True, then automatically accept SDK license
# agreements. This is intended for automation like CI/CD.
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter together with android.entrypoint to set custom Java class instead of org.kivy.android.PythonActivity
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
# use that parameter to provide a valid xml quick fix, exit codes will be appended to your xml
#android.extra_manifest_xml = ./src/android/extra_manifest.xml

# (str) Extra xml to write directly inside the <manifest><application> tag of AndroidManifest.xml
# use that parameter to provide a valid xml quick fix, exit codes will be appended to your xml
#android.extra_manifest_application_xml = ./src/android/extra_manifest_application.xml

# (str) gradle dependencies to add (see buildozer.spec)
#android.gradle_dependencies =

# (bool) Enable AndroidX support. Enable when 'android.gradle_dependencies'
# contains an 'androidx' package, or any of the libraries you use need AndroidX.
#android.enable_androidx = True

# (list) add java jars to add to the libs so that python-for-android will accept them.
# Space separated relative path to libraries
#android.add_jars = foo.jar,bar.jar,path/to/more/*.jar

# (list) List of Java files to add to the android project (can be str or a list of strings)
#android.add_src =

# (list) AAR archives to add to the android project
#android.add_aars =

# (list) Put these files as lands of gradle project
# libraries that you want to make available to your app
#android.add_libs_armeabi_v7a = lib/android/libfoo.so
#android.add_libs_arm64_v8a = libs/arm64-v8a/libfoo.so
#android.add_libs_x86 = libs/x86/libfoo.so
#android.add_libs_x86_64 = libs/x86_64/libfoo.so

# (bool) copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (int) overrides automatic versionCode computation (used in reverse order)
#android.versioncode = 1

# (str) overrides automatic versioncode computation (used in reverse order)
#android.minsdk = 21

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True

# (str) XML file for custom backup rules (see android.allow_backup)
#android.backup_rules =

# (str) If you need to plan Android release variants (debug/release), specify here the paths to the keystore
#android.release_artifact = aab

# (str) The format used to package the app for release mode (aab or apk or aar).
#android.release_artifact = apk

# (str) Path to a custom keystore file
#android.keystore =

# (str) Password to your keystore
#android.keyalias =
#android.keyalias_password =
#android.keystore_password =

# (list) Pattern to allow when copying files to distribution directory
#android.include_patterns =

# (list) Pattern to exclude when copying files to distribution directory
#android.exclude_patterns =

# (str) Python for android branch to use, defaults to master
#p4a.branch = master

# (str) python-for-android specific commit to use, defaults to HEAD and must be found in p4a.branch
#p4a.commit = HEAD

# (str) python-for-android git clone directory (if empty, it will be automatically cloned from github)
#p4a.source_dir =

# (str) should be kept False unless you know what you're doing
#p4a.local_recipes =

# (str) Filename to the hook for p4a
#p4a.hook =

# (str) Bootstrap to use for android builds
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to run ADB server
# android.adb_port = 5037

# (bool) If True, then slap your application in /system/app
#android.strip = False

# (bool) If True, then use debug signing instead of release signing
#android.debug_signing = True

# (str) Build tools version to use (e.g. 30.0.3, 33.0.2)
android.build_tools_version = 33.0.2

#
# iOS specific
#

# (str) Path to a custom xcodeproj location
#ios.codesign.allow_thinking_caps = True

# (bool) Whether to sign the code using xcode (only available on macOS)
#ios.codesign.use_codesign = True

# (str) Name of the certificate to use for signing the code
#ios.codesign.certificate =

# (str) Use a custom provisioning profile
#ios.codesign.provisionid =

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = no, 1 = yes)
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. .apk, .aab) storage
# bin_dir = ./bin

#    -----------------------------------------------------------------------------
#    List as sections
#
#    You can define all the "list" properties above using "[app@SECTION]"
#    syntax in the spec file where SECTION is the spec file name without .spec
#    extension.
#    -----------------------------------------------------------------------------

# inflight
# ...
