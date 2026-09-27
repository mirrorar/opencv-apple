<!-- summary:tagline -->
OpenCV 4.3.0 xcframework for iOS, distributed via Swift Package Manager.
<!-- /summary:tagline -->

<!-- summary:paragraph -->
opencv-apple packages the prebuilt OpenCV 4.3.0 xcframework for iOS as a Swift Package Manager binary dependency, so consumers get OpenCV without compiling it from source. The package is stable and published at version 4.3.0 targeting iOS 15+. Current slices cover arm64 (physical devices) and x86_64 (simulator on Intel; Apple Silicon uses Rosetta).
<!-- /summary:paragraph -->

# opencv-apple

OpenCV 4.3.0 packaged as an xcframework for Apple platforms, distributed via Swift Package Manager.

## Architectures

| Slice | Purpose |
|-------|---------|
| arm64-iphoneos | Physical iOS devices |
| x86_64-iphonesimulator | Simulator on Intel Macs (Apple Silicon runs via Rosetta) |

## Getting Started

Add to your `Package.swift`:

```swift
dependencies: [
    .package(url: "https://github.com/mirrorar/opencv-apple.git", exact: "4.3.0")
]
```

Or in Xcode: **File > Add Package Dependencies** and enter the repository URL.

## Architecture

- `Package.swift` — the entire package; declares a single binary target pointing to the hosted xcframework zip
- `opencv2.xcframework.zip` — hosted on GitHub Releases (not in this repo); fetched and checksum-verified by SPM at resolution time
- No Swift source files — the library surface is OpenCV's C++/ObjC API from the xcframework itself

## Status

See [STATUS.md](STATUS.md) for current focus and active work.

## License

OpenCV is released under the [BSD 3-Clause License](https://opencv.org/license/).
