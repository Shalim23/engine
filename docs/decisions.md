# Decisions

## Requirements
- Minimal 2D game engine with a demo game.
- C++23 or newer with modules; non-module third-party code is wrapped in modules.
- Own ECS.
- SDL3 backend for rendering, images and audio.
- Dear ImGui editor with all panels detachable; the main window is only the viewport.
- Editor panels dock with each other, never into the main window.
- Objects can be clicked and dragged in the viewport, also with panels detached.
- AI support for live work in the editor.
- Windows only.
- Changes to `main` by anyone but the owner need a pull request approved by the owner.

## Choices
Status: `assumed` (unproven), `confirmed`, `replaced` (name the new choice).

| Choice | Status | Confirmed when |
|---|---|---|
| Demo: top-down action game with one tilemap, sprites, collision and sound | assumed | it is playable |
| AI access through an MCP server, no built-in chat | assumed | an agent changes an entity in the running editor |
| Live editing covers scenes and assets, not C++ hot reload | assumed | the demo is built without needing hot reload |
| Own math, 2D collision and physics | assumed | the demo runs on them |
| Third-party: SDL3 with its image, audio and font libraries, Dear ImGui, a JSON library | assumed | each is used only through its wrapper |
| Render with `SDL_GPU`; the ImGui `SDL_Renderer` backend has no multi-viewport support | assumed | a detached panel renders in its own window |
| MSVC standard library and Windows SDK from system-wide Build Tools | replaced (project-local toolchain) | |
| Clang, CMake, Ninja, `import std`; project-local toolchain in `.toolchain/`, MSVC standard library and Windows SDK via `portable-msvc.py` | confirmed | a clean checkout builds with one command |
| Setup script `tools/setup.py`, run with an installed Python 3.9 or newer; the Python version is not pinned; running it accepts the Visual Studio license; `tools/build.py` runs it, then configures and builds | confirmed | a clean checkout builds with one command |
| Toolchain paths live in `cmake/toolchain.cmake` and the C runtime is linked statically, so builds, clangd and debugging need no activated shell | confirmed | Zed, opened normally, completes and hits a breakpoint |
| Zed editor | confirmed | completion works across modules and a breakpoint is hit |
| All editor changes go through one command layer | assumed | panels, undo/redo and MCP use it |
| Module interfaces in `.cppm`, implementations in `.cpp`; partitions only for large modules | confirmed | a split module with a partition builds and works in Zed |

## Risks
- Editor: clangd module support is experimental; it needs `--experimental-modules-support` and the compiler's Clang version.
- Setup: the stated Python minimum, 3.9, is untested.
