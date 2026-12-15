// lift.swift <entrada> <saida_mascara.png> : máscara de primeiro plano (Vision, VNGenerateForegroundInstanceMaskRequest), em tons de cinza no tamanho da entrada
import Foundation
import Vision
import CoreImage
import AppKit
let args = CommandLine.arguments
guard args.count >= 3 else { print("uso: lift <entrada> <saida_mascara.png>"); exit(2) }
let url = URL(fileURLWithPath: args[1])
guard let ci = CIImage(contentsOf: url) else { print("não abriu"); exit(1) }
let handler = VNImageRequestHandler(ciImage: ci, options: [:])
let req = VNGenerateForegroundInstanceMaskRequest()
do { try handler.perform([req]) } catch { print("erro: \(error)"); exit(1) }
guard let obs = req.results?.first else { print("nenhum primeiro plano"); exit(1) }
let buf = try obs.generateScaledMaskForImage(forInstances: obs.allInstances, from: handler)
let mask = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
let cs = CGColorSpaceCreateDeviceGray()
guard let cg = ctx.createCGImage(mask, from: mask.extent, format: .L8, colorSpace: cs) else { print("falhou cg"); exit(1) }
let rep = NSBitmapImageRep(cgImage: cg)
let png = rep.representation(using: .png, properties: [:])!
try png.write(to: URL(fileURLWithPath: args[2]))
print("ok \(Int(mask.extent.width))x\(Int(mask.extent.height)) instâncias=\(obs.allInstances.count)")
