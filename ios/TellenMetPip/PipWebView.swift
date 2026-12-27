import SwiftUI
import WebKit

/// Toont het spel (Web/index.html) volledig offline in een WKWebView.
/// Sterren, spelers, agenda en huisje worden in localStorage bewaard;
/// die blijft op het toestel staan zolang de app geïnstalleerd is.
struct PipWebView: UIViewRepresentable {

    func makeCoordinator() -> Coordinator { Coordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.websiteDataStore = .default()   // blijvende opslag (localStorage)

        // Kleine aanpassingen zodat het als een echte app aanvoelt:
        // geen tekstselectie, geen vergrootglas/menu bij lang drukken, geen grijze tik-flits.
        let css = """
        *{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}
        input,textarea{-webkit-user-select:text;user-select:text}
        html,body{overscroll-behavior:none}
        """
        let js = """
        (function(){var s=document.createElement('style');s.textContent=\(jsString(css));document.head.appendChild(s);})();
        """
        config.userContentController.addUserScript(
            WKUserScript(source: js, injectionTime: .atDocumentEnd, forMainFrameOnly: true))

        let web = WKWebView(frame: .zero, configuration: config)
        let bg = UIColor(named: "LaunchBackground") ?? .systemBackground
        web.isOpaque = false
        web.backgroundColor = bg
        web.scrollView.backgroundColor = bg
        web.scrollView.contentInsetAdjustmentBehavior = .never   // het spel regelt zelf de veilige randen
        web.scrollView.showsVerticalScrollIndicator = false
        web.scrollView.showsHorizontalScrollIndicator = false
        web.scrollView.minimumZoomScale = 1
        web.scrollView.maximumZoomScale = 1
        web.scrollView.delegate = context.coordinator
        web.allowsLinkPreview = false
        web.allowsBackForwardNavigationGestures = false
        web.navigationDelegate = context.coordinator
        #if DEBUG
        if #available(iOS 16.4, *) { web.isInspectable = true }   // Safari > Ontwikkel
        #endif

        if let url = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "Web") {
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        return web
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate, UIScrollViewDelegate {
        // Niet inzoomen met twee vingers.
        func viewForZooming(in scrollView: UIScrollView) -> UIView? { nil }

        // Kindveilig: het spel blijft altijd binnen de app, nooit naar het internet.
        func webView(_ webView: WKWebView,
                     decidePolicyFor navigationAction: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            let scheme = navigationAction.request.url?.scheme ?? ""
            decisionHandler(["file", "about", "data", "blob"].contains(scheme) ? .allow : .cancel)
        }

        // Als iOS het webproces ooit afsluit (weinig geheugen), herladen we het spel.
        func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
            webView.reload()
        }
    }
}

private func jsString(_ s: String) -> String {
    let data = try! JSONSerialization.data(withJSONObject: [s])
    let arr = String(data: data, encoding: .utf8)!
    return String(arr.dropFirst().dropLast())
}
