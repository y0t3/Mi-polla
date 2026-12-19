package ar.mipolla.personal;

import android.app.Activity;
import java.io.ByteArrayInputStream;
import java.io.FilterInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import android.content.Intent;
import android.graphics.Color;
import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import androidx.webkit.WebViewAssetLoader;

public class MainActivity extends Activity {
    private WebView web;
    private static final String LOCAL_HOST = "appassets.androidplatform.net";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(Color.rgb(8,11,22));
        getWindow().setNavigationBarColor(Color.rgb(8,11,22));

        // Intermediario LOCAL para la API pública de Viví Tu Suerte:
        // evita el bloqueo CORS sin exponer un puente JavaScript nativo.
        // La web solo puede pedir fechas YYYY-MM-DD; el dominio destino es fijo.
        final WebViewAssetLoader.PathHandler viviNocturna = relativePath -> {
            if (relativePath == null ||
                !relativePath.matches("^\\d{4}-\\d{2}-\\d{2}\\.json$")) return null;
            HttpURLConnection connection = null;
            try {
                final String date = relativePath.substring(0, 10);
                String endpoint = "https://vivitusuerte.com/api/juegos/pizarras?fecha="
                    + date + "&url=ciudad";
                connection = (HttpURLConnection) new URL(endpoint).openConnection();
                connection.setRequestMethod("GET");
                connection.setConnectTimeout(6500);
                connection.setReadTimeout(6500);
                connection.setUseCaches(false);
                connection.setRequestProperty("Accept", "application/json");
                connection.setRequestProperty("Cache-Control", "no-cache");
                connection.setRequestProperty("User-Agent", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/125 Safari/537.36");
                connection.setRequestProperty("Referer", "https://vivitusuerte.com/pizarra/ciudad");
                if (connection.getResponseCode() != 200) {
                    connection.disconnect();
                    return failedVivi();
                }
                final HttpURLConnection open = connection;
                InputStream stream = new FilterInputStream(connection.getInputStream()) {
                    @Override public void close() throws IOException {
                        try { super.close(); } finally { open.disconnect(); }
                    }
                };
                return new WebResourceResponse("application/json", "UTF-8", stream);
            } catch (Exception e) {
                if (connection != null) connection.disconnect();
                return failedVivi();
            }
        };
        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
            .addPathHandler("/vivi/", viviNocturna)
            .build();

        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(8,11,22));
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setAllowFileAccess(false);
        web.getSettings().setAllowContentAccess(false);
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return loader.shouldInterceptRequest(request.getUrl());
            }
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                if (LOCAL_HOST.equals(request.getUrl().getHost())) return false;
                try {
                    Intent intent = new Intent(Intent.ACTION_VIEW, request.getUrl());
                    startActivity(intent);
                } catch (Exception ignored) {}
                return true;
            }
        });
        setContentView(web);
        web.loadUrl("https://" + LOCAL_HOST + "/assets/www/index.html");
    }

    private static WebResourceResponse failedVivi() {
        return new WebResourceResponse("application/json", "UTF-8",
            new ByteArrayInputStream("{\"error\":1,\"datos\":{}}".getBytes(StandardCharsets.UTF_8)));
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (web != null) {
            web.evaluateJavascript("(window.miPollaBack && window.miPollaBack()) ? true : false", result -> {
                if ("true".equals(result)) return;
                if (web.canGoBack()) web.goBack();
                else MainActivity.super.onBackPressed();
            });
        } else super.onBackPressed();
    }

    @Override
    protected void onDestroy() {
        if (web != null) {
            web.destroy();
            web = null;
        }
        super.onDestroy();
    }
}
