# opencv-apple

OpenCV 4.3.0 packaged as an xcframework for Apple platforms, distributed via Swift Package Manager.

## Architectures

| Slice | Purpose |
|-------|---------|
| arm64-iphoneos | Physical iOS devices |
| x86_64-iphonesimulator | Simulator on Intel Macs (Apple Silicon runs via Rosetta) |

## Usage

Add to your `Package.swift`:

```swift
dependencies: [
    .package(url: "https://github.com/mirrorar/opencv-apple.git", exact: "4.3.0")
]
```

Or in Xcode: **File > Add Package Dependencies** and enter the repository URL.

## License

OpenCV is released under the [BSD 3-Clause License](https://opencv.org/license/).
