# Gotchas
- clangd crashes when it reuses the module files CMake built: `.clangd` removes `-fmodule-file=*` to stop that.
- `clangd --check` reports 0 errors even when it cannot build `std`: search its log for `E[`.
- A configured build directory ignores changes to `cmake/toolchain.cmake`: reconfigure with `cmake --preset debug --fresh`.
- LLVM's `.tar.zst`: Windows `tar` cannot unpack it (`Frame requires too much memory for decoding`) and Python before 3.14 has no zstd support. Use the `.tar.xz`.
- LLVM's x64 Windows `.tar.xz` has no `lldb` or `lldb-dap`; Zed debugs with the CodeLLDB it downloads itself.
- Not every LLVM release has an x64 Windows archive (23.1.8 does not): check before changing the version.
