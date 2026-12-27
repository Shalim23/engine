# Decisions

## Requirements
- Minimal 2D game engine with a demo game.
- C++23 or newer with modules; non-module third-party code is wrapped in modules.
- Own ECS.
- SDL3 backend for rendering, images and audio.
- Dear ImGui editor with all panels detachable; the main window is only the viewport.
- AI support for live work in the editor.
- Windows only.
- Changes to `main` by anyone but the owner need a pull request approved by the owner.

## Choices
Status: `assumed` (unproven), `confirmed`, `replaced` (name the successor).

| ID | Choice | Status | Confirmed when |
|---|---|---|---|
| D1 | Project name `engine` | confirmed | the repository is published under it |
| D2 | Demo: top-down action game with one tilemap, sprites, collision and sound | assumed | it is playable |
| D3 | AI access through an MCP server, no built-in chat | assumed | an agent changes an entity in the running editor |
| D4 | Live editing covers scenes and assets, not C++ hot reload | assumed | the demo is built without needing hot reload |
| D5 | Panels dock with each other, never into the main window | assumed | it works in the editor |
| D6 | Objects can be clicked and dragged in the viewport | assumed | it works with the panels detached |
| D7 | Own math, 2D collision and physics | assumed | the demo runs on them |
| D8 | Third-party: SDL3 with its image, audio and font libraries, Dear ImGui, a JSON library | assumed | each is used only through its wrapper |
| D9 | Render with `SDL_GPU`; the ImGui `SDL_Renderer` backend has no multi-viewport support | assumed | a detached panel renders in its own window |
| D10 | Clang, CMake, Ninja, `import std`; MSVC standard library and Windows SDK from Build Tools | assumed | a clean checkout builds with one command |
| D11 | Zed editor | assumed | completion works across modules and a breakpoint is hit |
| D12 | All editor changes go through one command layer | assumed | panels, undo/redo and MCP use it |
| D13 | MIT license | confirmed | the repository is published with it |

## Risks
- D10: `import std` with Clang and the MSVC standard library is untested. Fallbacks: the MSVC compiler, or standard headers inside wrapper modules.
- D11: clangd needs `--experimental-modules-support` and the compiler's Clang version. Windows debugging from Zed is untested; fallback: an external debugger.
