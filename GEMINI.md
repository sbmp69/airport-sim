# Airport Empire — Project Instructions (`GEMINI.md`)

## Project Identity
- **Game Name**: Airport Empire
- **Engine**: Godot 4.8 (`4.8.stable.official`)
- **Language**: Typed GDScript
- **Renderer**: Compatibility (`gl_compatibility`) for broad Android mobile support
- **Target Platform**: Android smartphones (with PC/iOS-compatible architecture)
- **Repository**: `https://github.com/sbmp69/airport-sim.git`

## Architecture & Coding Conventions
- Keep systems modular under `scripts/managers/` (`AirportManager`, `FlightManager`, `AircraftManager`, `PassengerManager`, `EconomyManager`, `ConstructionManager`, `SaveManager`, `UIManager`).
- Use Godot signals for loose coupling between simulation managers and UI.
- Use typed GDScript (`var cash: int = 5000`, `func start_flight() -> void:`).
- Avoid monolithic scripts; keep each scene and script focused on a single responsibility.
- Target mobile performance: low-poly 3D geometry, minimal real-time shadows, object pooling for passengers/vehicles, and Compatibility renderer.

## Development Workflow
- Work in small, testable milestones (Milestone 0 -> Milestone 7).
- Verify scenes and scripts with `Godot_v4.8-stable_win64_console.exe --headless --quit` or by running the project after each milestone.
- Commit stable milestones to Git.
