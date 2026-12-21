package com.iqamly.app;

import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;

import androidx.core.content.FileProvider;

import com.getcapacitor.BridgeActivity;

import java.io.File;
import java.io.FileOutputStream;

/**
 * Iqamly: a WebView that opens https://iqamly.com (see capacitor.config.json).
 * Pages there check for window.IqamlyAndroid (static/assets/app.js) and use it for the two things
 * a plain WebView cannot do: print / save as PDF (CV maker) and save a file made in the page (.ics reminders).
 * Only iqamly.com is loaded inside the app; every other site opens in the phone's browser.
 */
public class MainActivity extends BridgeActivity {

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getBridge().getWebView().addJavascriptInterface(new Native(), "IqamlyAndroid");
    }

    class Native {
        @JavascriptInterface
        public void print() {
            runOnUiThread(() -> {
                WebView wv = getBridge().getWebView();
                PrintManager pm = (PrintManager) getSystemService(PRINT_SERVICE);
                if (pm != null) pm.print("Iqamly", wv.createPrintDocumentAdapter("Iqamly"), new PrintAttributes.Builder().build());
            });
        }

        @JavascriptInterface
        public void saveFile(String name, String mime, String base64) {
            try {
                File dir = new File(getCacheDir(), "shared");
                if (!dir.exists() && !dir.mkdirs()) return;
                String safe = (name == null || name.isEmpty() ? "iqamly-file" : name).replaceAll("[^A-Za-z0-9._-]", "_");
                File f = new File(dir, safe);
                try (FileOutputStream out = new FileOutputStream(f)) {
                    out.write(Base64.decode(base64, Base64.DEFAULT));
                }
                Uri uri = FileProvider.getUriForFile(MainActivity.this, getPackageName() + ".fileprovider", f);
                Intent send = new Intent(Intent.ACTION_SEND);
                send.setType(mime == null || mime.isEmpty() ? "application/octet-stream" : mime);
                send.putExtra(Intent.EXTRA_STREAM, uri);
                send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                runOnUiThread(() -> startActivity(Intent.createChooser(send, safe)));
            } catch (Exception ignored) {
            }
        }
    }
}
