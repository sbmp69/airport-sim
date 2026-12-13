extends Node

const RegionalAircraftScript = preload("res://scripts/aircraft/RegionalAircraft.gd")
const EconomyManagerScript = preload("res://scripts/managers/EconomyManager.gd")
const PassengerScript = preload("res://scripts/passengers/Passenger.gd")

@export var passenger_scene: PackedScene
@export var aircraft: Node3D
@export var economy: Node
@export var hud: Control
@export var spawn_point: Node3D
@export var boarding_point: Node3D
@export var taxi_waypoints: Array[Node3D] = []

var _pending_passengers: int = 0
var _spawn_timer: float = 0.0
var _passengers_to_spawn: int = 0


func _ready() -> void:
	call_deferred("_init_connections")


func _init_connections() -> void:
	if economy and hud:
		economy.cash_changed.connect(hud.update_cash)
		economy.stats_changed.connect(hud.update_stats)
		hud.update_cash(economy.cash)
		hud.update_stats(economy.flights_completed, economy.passengers_served)

	if aircraft:
		aircraft.state_changed.connect(_on_aircraft_state_changed)
		aircraft.flight_completed.connect(_on_flight_completed)
		_on_aircraft_state_changed(aircraft.current_state)

	if hud:
		hud.launch_requested.connect(_on_launch_requested)


func _process(delta: float) -> void:
	if _passengers_to_spawn > 0:
		_spawn_timer -= delta
		if _spawn_timer <= 0.0:
			_spawn_passenger()
			_passengers_to_spawn -= 1
			_spawn_timer = 0.45


func _on_launch_requested() -> void:
	if not aircraft or aircraft.current_state != RegionalAircraftScript.State.PARKED:
		return
	aircraft.start_boarding()
	_passengers_to_spawn = 6
	_pending_passengers = 6
	_spawn_timer = 0.1


func _spawn_passenger() -> void:
	if not passenger_scene or not spawn_point or not boarding_point:
		return
	var pax := passenger_scene.instantiate()
	get_parent().add_child(pax)
	var offset := Vector3(randf_range(-1.0, 1.0), 0.0, randf_range(-1.0, 1.0))
	pax.global_position = spawn_point.global_position + offset
	pax.boarded.connect(_on_passenger_boarded)
	pax.walk_to(boarding_point.global_position)


func _on_passenger_boarded(_pax: Node3D) -> void:
	if aircraft:
		aircraft.add_passenger()
	_pending_passengers -= 1
	if _pending_passengers <= 0 and aircraft and aircraft.current_state == RegionalAircraftScript.State.BOARDING:
		var pts: Array[Vector3] = []
		for wp in taxi_waypoints:
			if wp:
				pts.append(wp.global_position)
		aircraft.launch_flight(pts)


func _on_flight_completed(passenger_count: int, reward: int) -> void:
	if economy:
		economy.record_flight_completion(passenger_count, reward)


func _on_aircraft_state_changed(new_state: int) -> void:
	if not hud:
		return
	match new_state:
		RegionalAircraftScript.State.PARKED:
			hud.update_status("Ready at Gate", true)
		RegionalAircraftScript.State.BOARDING:
			hud.update_status("Boarding...", false)
		RegionalAircraftScript.State.TAXIING:
			hud.update_status("Taxiing to Runway", false)
		RegionalAircraftScript.State.TAKEOFF:
			hud.update_status("Taking Off!", false)
		RegionalAircraftScript.State.RETURNING:
			hud.update_status("Returning to Stand", false)
