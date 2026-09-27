<!-- summary:tagline -->
OpenCV 4.3.0 xcframework for iOS, distributed via Swift Package Manager.
<!-- /summary:tagline -->

<!-- summary:paragraph -->
opencv-apple packages the prebuilt OpenCV 4.3.0 xcframework for iOS as a Swift Package Manager binary dependency, so consumers get OpenCV without compiling it from source. The current release is `4.3.0-mirrorar.1` (OpenCV 4.3.0, iOS 15+), with slices for arm64 devices and a native arm64 + x86_64 simulator.
<!-- /summary:paragraph -->

# opencv-apple

OpenCV 4.3.0 packaged as an xcframework for Apple platforms, distributed via Swift Package Manager.

## Architectures

| Slice | Purpose |
|-------|---------|
| `ios-arm64` | Physical iOS devices |
| `ios-arm64_x86_64-simulator` | Simulator — native on Apple Silicon (arm64) and Intel (x86_64) |

## Versions

Tags follow the upstream OpenCV version; a `-mirrorar.N` suffix marks a repackaging of the same upstream build (a published release asset is never replaced, so a repackage needs its own tag).

| Tag | Contents |
|-----|----------|
| `4.3.0-mirrorar.1` | Adds the arm64 simulator slice. Device slice byte-identical to `4.3.0`. |
| `4.3.0` | Device arm64 + x86_64 simulator only. Kept for existing pins. |

## Getting Started

Add to your `Package.swift`:

```swift
dependencies: [
    .package(url: "https://github.com/mirrorar/opencv-apple.git", exact: "4.3.0-mirrorar.1")
]
```

Or in Xcode: **File > Add Package Dependencies** and enter the repository URL.

## Architecture

- `Package.swift` — the entire package; declares a single binary target pointing to the hosted xcframework zip
- `opencv2.xcframework.zip` — hosted on GitHub Releases (not in this repo); fetched and checksum-verified by SPM at resolution time
- No Swift source files — the library surface is OpenCV's C++/ObjC API from the xcframework itself
- `scripts/arm64-to-sim.py` — how the arm64 simulator slice is made (below)

## How the arm64 simulator slice is built

The upstream binary is the CocoaPods OpenCV 4.3.0 build, which predates Apple Silicon and has no arm64 simulator slice; OpenCV 4.3.0's own build scripts cannot produce one. Instead, the arm64 **device** library is retagged: each object's `LC_VERSION_MIN_IPHONEOS` is replaced by an `LC_BUILD_VERSION` for the iOS simulator (minOS 14.0). The objects have no header slack, so the script inserts alignment-preserving padding and shifts file offsets; code, data, symbols and relocations are copied unchanged. `xcrun vtool -set-build-version … -replace` fails on these objects ("not enough space"), which is why the script exists.

```bash
python3 scripts/arm64-to-sim.py <4.3.0>/ios-arm64/libopencv2.a objs
find objs -name '*.o' | sort > objlist.txt
xcrun libtool -static -o libopencv2-armsim.a -filelist objlist.txt
lipo -create libopencv2-armsim.a <4.3.0>/ios-x86_64-simulator/libopencv2.a -output libopencv2-sim.a
xcodebuild -create-xcframework \
  -library <4.3.0>/ios-arm64/libopencv2.a -headers <4.3.0>/ios-arm64/Headers \
  -library libopencv2-sim.a -headers <4.3.0>/ios-x86_64-simulator/Headers \
  -output opencv2.xcframework
zip -qry opencv2.xcframework.zip opencv2.xcframework
swift package compute-checksum opencv2.xcframework.zip
```

Verified for `4.3.0-mirrorar.1` (2026-09-27, Xcode 26.2): `nm -m` and `otool -tV` of the retagged library are identical to the device library; MirrorARKit-iOS `MirrorARCoreTests` pass on a native arm64 simulator (282 tests, 0 failures) and on x86_64; device build unchanged.

## Status

See [STATUS.md](STATUS.md) for current focus and active work.

## License

OpenCV is released under the [BSD 3-Clause License](https://opencv.org/license/).
