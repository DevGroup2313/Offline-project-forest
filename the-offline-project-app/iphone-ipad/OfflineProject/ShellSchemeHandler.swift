import Foundation
import WebKit

/* THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED.

   Serves the bundled www folder (the site: the hall, its folders and the five apps it carries) at the app's own scheme
   (offline-project://hall/...), a stable origin whose storage persists on the device, with no network and no browser.
   Each request is found by its whole path inside www (apps/clavis.html, assets/icons/..., fonts/...), never by its last
   name alone, and never outside www. Large files are mapped rather than read, so the 71 MB Ingenium page does not need
   71 MB of memory to be served. */
final class ShellSchemeHandler: NSObject, WKURLSchemeHandler {

    private static let root: URL? = Bundle.main.resourceURL?.appendingPathComponent("www", isDirectory: true).standardizedFileURL

    func webView(_ webView: WKWebView, start urlSchemeTask: WKURLSchemeTask) {
        guard let url = urlSchemeTask.request.url, let root = ShellSchemeHandler.root else {
            urlSchemeTask.didFailWithError(URLError(.badURL))
            return
        }
        var rel = url.path.removingPercentEncoding ?? url.path
        while rel.hasPrefix("/") { rel.removeFirst() }
        if rel.isEmpty || rel.hasSuffix("/") { rel += "index.html" }
        let file = root.appendingPathComponent(rel).standardizedFileURL
        guard file.path.hasPrefix(root.path + "/"), !rel.split(separator: "/").contains(".."),
              let data = try? Data(contentsOf: file, options: .alwaysMapped) else {
            let missing = HTTPURLResponse(url: url, statusCode: 404, httpVersion: "HTTP/1.1",
                                          headerFields: ["Content-Type": "text/plain; charset=utf-8", "Content-Length": "0"])!
            urlSchemeTask.didReceive(missing)
            urlSchemeTask.didReceive(Data())
            urlSchemeTask.didFinish()
            return
        }
        let ext = file.pathExtension.lowercased()
        let type = ShellSchemeHandler.mimeType(for: ext)
        let text = type.hasPrefix("text/") || type == "application/json" || type == "application/javascript"
        let response = HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1",
                                       headerFields: ["Content-Type": text ? type + "; charset=utf-8" : type,
                                                      "Content-Length": String(data.count),
                                                      "Cache-Control": "no-cache"])!
        urlSchemeTask.didReceive(response)
        urlSchemeTask.didReceive(data)
        urlSchemeTask.didFinish()
    }

    func webView(_ webView: WKWebView, stop urlSchemeTask: WKURLSchemeTask) {}

    private static func mimeType(for ext: String) -> String {
        switch ext {
        case "html", "htm":          return "text/html"
        case "css":                  return "text/css"
        case "js", "mjs":            return "application/javascript"
        case "json", "webmanifest":  return "application/json"
        case "txt", "csl", "xml":    return ext == "txt" ? "text/plain" : "application/xml"
        case "png":                  return "image/png"
        case "jpg", "jpeg":          return "image/jpeg"
        case "webp":                 return "image/webp"
        case "gif":                  return "image/gif"
        case "svg":                  return "image/svg+xml"
        case "ico":                  return "image/x-icon"
        case "woff2":                return "font/woff2"
        case "woff":                 return "font/woff"
        case "ttf":                  return "font/ttf"
        case "wasm":                 return "application/wasm"
        case "mp3":                  return "audio/mpeg"
        case "wav":                  return "audio/wav"
        case "mp4":                  return "video/mp4"
        case "pdf":                  return "application/pdf"
        default:                     return "application/octet-stream"
        }
    }
}
