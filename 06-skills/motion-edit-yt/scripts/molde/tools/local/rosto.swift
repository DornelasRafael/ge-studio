// rosto.swift <imagem> : caixas de rosto (Vision) em px da imagem, origem em cima à esquerda: x0 y0 x1 y1 e o centro dos olhos
import Foundation
import Vision
import CoreImage
let args = CommandLine.arguments
guard args.count >= 2, let ci = CIImage(contentsOf: URL(fileURLWithPath: args[1])) else { print("uso: rosto <imagem>"); exit(2) }
let W = ci.extent.width, H = ci.extent.height
let req = VNDetectFaceLandmarksRequest()
let h = VNImageRequestHandler(ciImage: ci, options: [:])
try h.perform([req])
for f in req.results ?? [] {
    let b = f.boundingBox
    let x0 = b.minX * W, x1 = b.maxX * W, y0 = (1 - b.maxY) * H, y1 = (1 - b.minY) * H
    var olhos = ""
    if let l = f.landmarks, let le = l.leftPupil?.normalizedPoints.first, let re = l.rightPupil?.normalizedPoints.first {
        let px = { (p: CGPoint) -> (Double, Double) in (Double(b.minX + p.x * b.width) * Double(W), Double(1 - (b.minY + p.y * b.height)) * Double(H)) }
        let a = px(le), c = px(re)
        olhos = String(format: " olhos %.1f %.1f %.1f %.1f", a.0, a.1, c.0, c.1)
    }
    print(String(format: "rosto %.1f %.1f %.1f %.1f", x0, y0, x1, y1) + olhos)
}
