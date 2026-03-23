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
            url: "https://github.com/mirrorar/opencv-apple/releases/download/4.3.0/opencv2.xcframework.zip",
            checksum: "051744e74227bf4e2f1423a8143812e5a1624facdb37993d2a444aeb4198ce09"
        )
    ]
)
