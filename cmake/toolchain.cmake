get_filename_component(root "${CMAKE_CURRENT_LIST_DIR}/../.toolchain" ABSOLUTE)
file(GLOB vc "${root}/msvc/VC/Tools/MSVC/*")
file(GLOB sdk_bin "${root}/msvc/Windows Kits/10/bin/*")
get_filename_component(sdk "${sdk_bin}" NAME)

set(CMAKE_CXX_COMPILER "${root}/llvm/bin/clang++.exe")
set(CMAKE_MAKE_PROGRAM "${root}/ninja/ninja.exe" CACHE FILEPATH "")
set(CMAKE_RC_COMPILER "${sdk_bin}/x64/rc.exe")
set(CMAKE_MT "${sdk_bin}/x64/mt.exe" CACHE FILEPATH "")
set(CMAKE_CXX_FLAGS_INIT "-Xmicrosoft-visualc-tools-root \"${vc}\" \
-Xmicrosoft-windows-sdk-root \"${root}/msvc/Windows Kits/10\" \
-Xmicrosoft-windows-sdk-version ${sdk}")
set(CMAKE_CXX_STDLIB_MODULES_JSON "${vc}/modules/modules.json")
