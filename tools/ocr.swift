// OCR a PDF with macOS Vision (English). Usage: ocr in.pdf out.txt [cols]
// cols=2 for two-column prelims booklets: left column is read fully, then the right.
// ponytail: English only, since Vision has no Hindi; add tesseract `hin` if Hindi text is ever needed.
import Foundation
import PDFKit
import Vision

let args = CommandLine.arguments
let twoCols = args.count > 3 && args[3] == "2"
guard args.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("usage: ocr in.pdf out.txt\n".data(using: .utf8)!); exit(1)
}
var out = ""
for i in 0..<doc.pageCount {
    guard let page = doc.page(at: i) else { continue }
    let box = page.bounds(for: .mediaBox)
    let scale: CGFloat = 3
    let w = Int(box.width * scale), h = Int(box.height * scale)
    let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                        space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    ctx.setFillColor(.white); ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["en-US"]
    req.usesLanguageCorrection = true
    try VNImageRequestHandler(cgImage: ctx.makeImage()!).perform([req])
    let lines = (req.results ?? [])
        .compactMap { o -> (CGRect, String)? in
            guard let c = o.topCandidates(1).first, c.confidence >= 0.5 else { return nil }  // drops most Devanagari noise
            return (o.boundingBox, c.string)
        }
        .sorted { a, b in
            if twoCols, (a.0.midX < 0.5) != (b.0.midX < 0.5) { return a.0.midX < 0.5 }
            return abs(a.0.midY - b.0.midY) > 0.008 ? a.0.midY > b.0.midY : a.0.minX < b.0.minX
        }
    out += "=== Page \(i + 1) ===\n" + lines.map { $0.1 }.joined(separator: "\n") + "\n\n"
}
try out.write(toFile: args[2], atomically: true, encoding: .utf8)
