# Airport Empire — Technical Architecture

## 1. Engine & Renderer
- **Godot**: `4.8.stable`
- **Renderer**: `gl_compatibility` (Compatibility) for Android performance on low/mid-tier devices.

## 2. Folder Structure
- `scenes/main/` — Root `Main.tscn`
- `scenes/airport/` — Ground, Runway, Taxiway, ParkingStand
- `scenes/terminal/` — Terminal, BoardingGate
- `scenes/aircraft/` — Aircraft scenes
- `scenes/passengers/` — Passenger scenes
- `scenes/ui/` — HUD and management panels
- `scripts/managers/` — Autoload/scene managers (`GameManager`, `EconomyManager`, `FlightManager`, `PassengerManager`)
- `scripts/aircraft/` — Aircraft state machine & waypoint movement
- `scripts/passengers/` — Passenger state machine & movement

## 3. Core Systems & Signals
- `EconomyManager`: Tracks `cash`, `total_revenue`, `total_expenses`, emits `cash_changed(new_amount)`.
- `FlightManager`: Manages flight states (`PARKED`, `BOARDING`, `TAXIING`, `TAKEOFF`, `COMPLETED`, `APPROACHING`, `LANDING`), emits `flight_completed(reward)`.
- `PassengerManager`: Spawns/pools passengers, assigns them to gates/flights.
