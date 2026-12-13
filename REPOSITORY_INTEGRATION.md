# Repository Integration Report

This document tracks the five external GitHub repositories evaluated for **Airport Empire**.

| Repository | Purpose | Status | Compatibility | Essential / Optional |
| :--- | :--- | :--- | :--- | :--- |
| [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) | Godot MCP server for editor/CLI integration | Installed globally (`@coding-solo/godot-mcp`); configured in `mcp_config.json` | Antigravity 2.0 did not load custom stdio MCP entries; fallback to direct `Godot_v4.8-stable_win64_console.exe` CLI works | Optional (CLI fallback active) |
| [donchitos/claude-code-game-studios](https://github.com/donchitos/claude-code-game-studios) | Studio agent roles & gamedev workflows | Inspected | Adapted role/milestone discipline into `GEMINI.md` and `docs/` without Claude Code hooks | Optional (Workflow reference) |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Portable `SKILL.md` gamedev patterns | Inspected | Compatible as reference patterns for Godot 3D, mobile UI, camera, and pooling | Optional (Reference) |
| [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | Original BGM & airport ambience generation (MIT) | Inspected; not installed locally | Requires ~10 GB disk + GPU (4–12 GB VRAM) or CPU; use cloud/pre-generated audio later in Milestone 6 | Optional (Milestone 6) |
| [NVlabs/motionbricks](https://github.com/NVlabs/motionbricks) | Neural motion/animation generation | Inspected; not installed | Requires CUDA NVIDIA GPU (RTX 30-series+); incompatible with Intel integrated graphics | Optional (Use Godot `AnimationPlayer` / procedural motion) |
