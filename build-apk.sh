#!/usr/bin/env bash
# Build a signed Nightshift APK from the single HTML file, with no Android
# Studio and no Gradle: JDK + Android build-tools only.
#
#   ./build-apk.sh                       # build nightshift.html as-is
#   ./build-apk.sh game.html 17 0.4.1    # html, versionCode, versionName
#
# First run downloads the toolchain (~640 MB) into $WORK (default ./.toolchain).
set -euo pipefail

HTML="${1:-nightshift.html}"
case "$HTML" in /*) ;; *) HTML="$PWD/$HTML" ;; esac   # absolute: the script cds into the work dir below
VCODE="${2:-16}"
VNAME="${3:-0.4-qa}"
WORK="${WORK:-$PWD/.toolchain}"
OUT="${OUT:-$PWD/out}"
PKG="com.divinestudio.nightshift"
APPNAME="Nightshift"
KS="${KS:-$PWD/nightshift-dev.jks}"
KP="${KP:-nightshift}"

mkdir -p "$WORK" "$OUT" && cd "$WORK"

# ---- toolchain (once) ----
if [ ! -x jdk/bin/java ]; then
  echo "downloading JDK 17..."
  curl -sL -o jdk.tar.gz "https://api.adoptium.net/v3/binary/latest/17/ga/linux/x64/jdk/hotspot/normal/eclipse"
  tar xzf jdk.tar.gz && rm -f jdk.tar.gz && mv jdk-* jdk
fi
export JAVA_HOME="$WORK/jdk"; export PATH="$JAVA_HOME/bin:$PATH"
if [ ! -x sdk/build-tools/36.0.0/aapt2 ]; then
  echo "downloading Android command line tools..."
  curl -sL -o cmdtools.zip "https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip"
  rm -rf sdk/cmt && mkdir -p sdk/cmt && unzip -q -o cmdtools.zip -d sdk/cmt
  mkdir -p sdk/cmdline-tools && rm -rf sdk/cmdline-tools/latest && mv sdk/cmt/cmdline-tools sdk/cmdline-tools/latest
  yes | sdk/cmdline-tools/latest/bin/sdkmanager --sdk_root="$WORK/sdk" --licenses >/dev/null
  sdk/cmdline-tools/latest/bin/sdkmanager --sdk_root="$WORK/sdk" "platforms;android-36" "build-tools;36.0.0" >/dev/null
fi
BT="$WORK/sdk/build-tools/36.0.0"; PLAT="$WORK/sdk/platforms/android-36/android.jar"

# ---- dev signing key (once; Play needs its own upload key, never this one) ----
if [ ! -f "$KS" ]; then
  echo "generating a local dev signing key at $KS"
  keytool -genkeypair -keystore "$KS" -alias nightshift -keyalg RSA -keysize 2048 \
    -validity 10000 -storepass "$KP" -keypass "$KP" \
    -dname "CN=Nightshift Dev, O=Independent, C=IN" >/dev/null 2>&1
fi

# ---- project ----
P="$WORK/app"; rm -rf "$P"; mkdir -p "$P/src/${PKG//.//}" "$P/assets" "$P/build/classes"
cp "$HTML" "$P/assets/index.html"

cat > "$P/AndroidManifest.xml" <<XML
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="$PKG" android:versionCode="$VCODE" android:versionName="$VNAME">
    <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="36" />
    <application android:label="$APPNAME" android:hardwareAccelerated="true" android:allowBackup="true">
        <activity android:name=".MainActivity" android:exported="true"
            android:screenOrientation="portrait"
            android:configChanges="orientation|screenSize|keyboardHidden"
            android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
XML

cat > "$P/src/${PKG//.//}/MainActivity.java" <<'JAVA'
package com.divinestudio.nightshift;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebSettings;
import android.webkit.WebView;

/* The whole game is assets/index.html. This activity is the frame around it:
   fullscreen, no title bar, screen kept awake, and the back button handed to
   the game so it can pause instead of closing mid-run. */
public class MainActivity extends Activity {
    private WebView web;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        web.setBackgroundColor(0xFF0A0A10);
        web.loadUrl("file:///android_asset/index.html");
        hideBars();
        setContentView(web);
    }

    private void hideBars() {
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE);
    }

    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) hideBars(); }

    /* back asks the game first: a live run pauses, a paused run goes to the menu
       (which saves the run), anything else exits */
    @Override public void onBackPressed() {
        if (web == null) { finish(); return; }
        web.evaluateJavascript("(window.__nsBack ? window.__nsBack() : 'exit')",
            new android.webkit.ValueCallback<String>() {
                @Override public void onReceiveValue(String v) {
                    if (v == null || v.indexOf("handled") < 0) finish();
                }
            });
    }
}
JAVA

# ---- compile, dex, link, align, sign ----
javac -nowarn -source 8 -target 8 -bootclasspath "$PLAT" -d "$P/build/classes" $(find "$P/src" -name '*.java')
"$BT/d8" --lib "$PLAT" --min-api 24 --output "$P/build" $(find "$P/build/classes" -name '*.class')

cd "$P"
"$BT/aapt2" link -o base.apk -I "$PLAT" --manifest AndroidManifest.xml -A assets \
  --min-sdk-version 24 --target-sdk-version 36 --version-code "$VCODE" --version-name "$VNAME"
(cd build && zip -q -u "$P/base.apk" classes.dex)
"$BT/zipalign" -f 4 base.apk aligned.apk
APK="$OUT/Nightshift-$VNAME-v$VCODE.apk"
"$BT/apksigner" sign --ks "$KS" --ks-pass "pass:$KP" --key-pass "pass:$KP" --out "$APK" aligned.apk
"$BT/apksigner" verify "$APK" >/dev/null
echo "OK: $APK  ($(stat -c%s "$APK") bytes, versionCode $VCODE)"
