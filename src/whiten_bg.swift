import AppKit
import CoreGraphics
import Foundation

func cleanToPureWhite(inputPath: String, outputPath: String) {
    guard let image = NSImage(contentsOfFile: inputPath),
          let cgImage = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        fatalError("Failed to load \(inputPath)")
    }
    let width = cgImage.width
    let height = cgImage.height
    let bytesPerPixel = 4
    let bytesPerRow = bytesPerPixel * width
    var pixels = [UInt8](repeating: 0, count: width * height * bytesPerPixel)

    let colorSpace = CGColorSpaceCreateDeviceRGB()
    guard let ctx = CGContext(
        data: &pixels,
        width: width,
        height: height,
        bitsPerComponent: 8,
        bytesPerRow: bytesPerRow,
        space: colorSpace,
        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
    ) else {
        fatalError("Failed to create CGContext")
    }
    ctx.draw(cgImage, in: CGRect(x: 0, y: 0, width: width, height: height))

    // Sample corner pixel to detect exact paper tone
    let cornerIdx = (5 * width + 5) * 4
    let bgR = Double(pixels[cornerIdx])
    let bgG = Double(pixels[cornerIdx + 1])
    let bgB = Double(pixels[cornerIdx + 2])
    print("\(URL(fileURLWithPath: inputPath).lastPathComponent): corner RGB = (\(Int(bgR)), \(Int(bgG)), \(Int(bgB)))")

    for i in stride(from: 0, to: pixels.count, by: 4) {
        let r = Double(pixels[i])
        let g = Double(pixels[i + 1])
        let b = Double(pixels[i + 2])

        // Distance from detected paper color
        let dr = r - bgR
        let dg = g - bgG
        let db = b - bgB
        let dist = sqrt(dr*dr + dg*dg + db*db)

        // Warm stone paper pixels (even slight grain) within dist <= 22 map cleanly to pure white #FFFFFF
        // Smooth transition from dist 22..38 preserves subtle drop shadows & anti-aliased line edges
        if dist <= 22.0 && r > 220 && g > 215 && b > 205 {
            pixels[i] = 255
            pixels[i + 1] = 255
            pixels[i + 2] = 255
        } else if dist < 38.0 && r > 200 && g > 195 && b > 185 {
            let t = (dist - 22.0) / 16.0 // 0 -> pure white, 1 -> original
            pixels[i] = UInt8(min(255, max(0, Int(255.0 * (1.0 - t) + r * t))))
            pixels[i + 1] = UInt8(min(255, max(0, Int(255.0 * (1.0 - t) + g * t))))
            pixels[i + 2] = UInt8(min(255, max(0, Int(255.0 * (1.0 - t) + b * t))))
        }
        pixels[i + 3] = 255
    }

    guard let outCG = ctx.makeImage() else { fatalError("Failed to make output CGImage") }
    let rep = NSBitmapImageRep(cgImage: outCG)
    guard let pngData = rep.representation(using: .png, properties: [:]) else {
        fatalError("Failed to encode PNG")
    }
    try! pngData.write(to: URL(fileURLWithPath: outputPath))
    print("Saved \(outputPath)")
}

let args = CommandLine.arguments
if args.count >= 3 && (args.count - 1) % 2 == 0 {
    for idx in stride(from: 1, to: args.count, by: 2) {
        cleanToPureWhite(inputPath: args[idx], outputPath: args[idx + 1])
    }
} else {
    let dir = URL(fileURLWithPath: FileManager.default.currentDirectoryPath).appendingPathComponent("assets").path
    for name in ["cover_workbench", "pr_lifecycle", "oss_ladder"] {
        cleanToPureWhite(inputPath: "\(dir)/\(name).png", outputPath: "\(dir)/\(name)_white.png")
    }
}
