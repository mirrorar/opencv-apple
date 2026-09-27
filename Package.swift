// swift-tools-version: 5.9

import PackageDescription

let package = Package(
    name: "opencv-apple",
    platforms: [
        .iOS(.v15)
    ],
    products: [
        .library(name: "opencv2", targets: ["opencv2"])
    ],
    targets: [
        .binaryTarget(
            name: "opencv2",
            url: "https://github.com/mirrorar/opencv-apple/releases/download/4.3.0-mirrorar.1/opencv2.xcframework.zip",
            checksum: "6b8c0026921b5cfd1cc9e295c7b2350a4d31eaf4a6dacd15294ec34fbca3903c"
        )
    ]
)
