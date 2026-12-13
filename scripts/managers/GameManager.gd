extends Node

const RegionalAircraftScript = preload("res://scripts/aircraft/RegionalAircraft.gd")

@export var passenger_scene: PackedScene
@export var aircraft: Node3D
@export var economy: Node
@export var flight_manager: Node
@export var construction_manager: Node
@export var progression_manager: Node
@export var day_night_manager: Node
@export var save_manager: Node
@export var hud: Control
@export var spawn_point: Node3D
@export var checkin_point: Node3D
@export var security_point: Node3D
@export var boarding_point: Node3D
@export var fuel_tanker: Node3D
@export var pushback_tug: Node3D
@export var taxi_waypoints: Array[Node3D] = []

var terminal_level: int = 1
var upgrade_cost: int = 10000
var _passive_bonus_per_flight: int = 0
var _cost_reduction_per_flight: int = 0
var _buildings_built: int = 0
var _pending_passengers: int = 0
var _spawn_timer: float = 0.0
var _passengers_to_spawn: int = 0
var _active_flight: Dictionary = {}


func _ready() -> void:
	call_deferred("_init_connections")


func _init_connections() -> void:
	if save_manager:
		var saved: Dictionary = save_manager.load_game()
		if not saved.is_empty():
			if economy:
				economy.cash = int(saved.get("cash", economy.starting_cash))
				economy.flights_completed = int(saved.get("flights_completed", 0))
				economy.passengers_served = int(saved.get("passengers_served", 0))
				economy.total_revenue = int(saved.get("total_revenue", 0))
				economy.total_expenses = int(saved.get("total_expenses", 0))
			terminal_level = int(saved.get("terminal_level", 1))
			if progression_manager:
				progression_manager.add_xp(int(saved.get("xp", 0)))

	if economy and hud:
		economy.cash_changed.connect(_on_cash_changed)
		economy.stats_changed.connect(hud.update_stats)
		_on_cash_changed(economy.cash)
		hud.update_stats(economy.flights_completed, economy.passengers_served, 0)

	if flight_manager and hud:
		flight_manager.schedule_updated.connect(hud.update_flight_info)
		hud.update_flight_info(flight_manager.get_current_flight())

	if progression_manager and hud:
		progression_manager.level_changed.connect(hud.update_level)
		progression_manager.achievement_unlocked.connect(_on_achievement_unlocked)

	if aircraft:
		aircraft.state_changed.connect(_on_aircraft_state_changed)
		aircraft.flight_completed.connect(_on_flight_completed)
		_on_aircraft_state_changed(aircraft.current_state)

	if hud:
		hud.launch_requested.connect(_on_launch_requested)
		hud.upgrade_requested.connect(_on_upgrade_requested)
		if day_night_manager:
			hud.day_night_toggled.connect(day_night_manager.toggle_day_night)
		if construction_manager:
			hud.populate_build_menu(construction_manager.CATALOG)
			hud.build_selected.connect(construction_manager.start_build)
			construction_manager.build_mode_changed.connect(hud.set_build_mode)
			construction_manager.building_placed.connect(_on_building_placed)


func _process(delta: float) -> void:
	if _passengers_to_spawn > 0:
		_spawn_timer -= delta
		if _spawn_timer <= 0.0:
			_spawn_passenger()
			_passengers_to_spawn -= 1
			_spawn_timer = max(0.15, 0.45 - (terminal_level - 1) * 0.08)


func _on_launch_requested() -> void:
	if not aircraft or aircraft.current_state != RegionalAircraftScript.State.PARKED:
		return
	_active_flight = flight_manager.get_current_flight() if flight_manager else {"pax": 6, "reward": 2500, "cost": 400}
	var pax_count: int = _active_flight.get("pax", 6)
	aircraft.start_boarding()
	if fuel_tanker and aircraft:
		fuel_tanker.dispatch_to(aircraft.global_position + Vector3(2.5, 0, 2.5))
	_passengers_to_spawn = pax_count
	_pending_passengers = pax_count
	_spawn_timer = 0.1


func _on_upgrade_requested() -> void:
	if economy and economy.spend(upgrade_cost):
		terminal_level += 1
		upgrade_cost = int(upgrade_cost * 1.6)
		_on_cash_changed(economy.cash)
		_save_progress()


func _on_cash_changed(new_cash: int) -> void:
	if hud:
		hud.update_cash(new_cash)
		hud.update_upgrade_button(terminal_level, upgrade_cost, new_cash >= upgrade_cost)


func _spawn_passenger() -> void:
	if not passenger_scene or not spawn_point or not boarding_point:
		return
	var pax := passenger_scene.instantiate()
	get_parent().add_child(pax)
	var offset := Vector3(randf_range(-1.0, 1.0), 0.0, randf_range(-1.0, 1.0))
	pax.global_position = spawn_point.global_position + offset
	pax.boarded.connect(_on_passenger_boarded)

	var path: Array[Vector3] = []
	if checkin_point:
		path.append(checkin_point.global_position + Vector3(randf_range(-0.5, 0.5), 0, 0))
	if security_point:
		path.append(security_point.global_position + Vector3(randf_range(-0.5, 0.5), 0, 0))
	path.append(boarding_point.global_position)
	pax.walk_path(path)


func _on_passenger_boarded(_pax: Node3D) -> void:
	if aircraft:
		aircraft.add_passenger()
	_pending_passengers -= 1
	if _pending_passengers <= 0 and aircraft and aircraft.current_state == RegionalAircraftScript.State.BOARDING:
		if pushback_tug:
			pushback_tug.dispatch_to(aircraft.global_position + Vector3(-3.0, 0, 0))
		var pts: Array[Vector3] = []
		for wp in taxi_waypoints:
			if wp:
				pts.append(wp.global_position)
		aircraft.launch_flight(pts)


func _on_building_placed(_id: String, _cost: int, bonus: int, cost_reduction: int) -> void:
	_passive_bonus_per_flight += bonus
	_cost_reduction_per_flight += cost_reduction
	_buildings_built += 1
	if progression_manager:
		progression_manager.add_xp(40)
		progression_manager.check_build_achievements(_buildings_built)


func _on_achievement_unlocked(title: String, reward: int) -> void:
	if economy:
		economy.add_revenue(reward)
	if hud:
		hud.show_achievement(title, reward)


func _on_flight_completed(passenger_count: int, _default_reward: int) -> void:
	var reward: int = _active_flight.get("reward", 2500) + (terminal_level - 1) * 400 + _passive_bonus_per_flight
	var cost: int = max(0, _active_flight.get("cost", 400) - _cost_reduction_per_flight)
	if economy:
		economy.record_flight_completion(passenger_count, reward, cost)
	if progression_manager:
		progression_manager.add_xp(50)
		if economy:
			progression_manager.check_flight_achievements(economy.flights_completed)
	if flight_manager:
		flight_manager.advance_schedule()
	_save_progress()


func _save_progress() -> void:
	if not save_manager or not economy:
		return
	save_manager.save_game({
		"cash": economy.cash,
		"flights_completed": economy.flights_completed,
		"passengers_served": economy.passengers_served,
		"total_revenue": economy.total_revenue,
		"total_expenses": economy.total_expenses,
		"terminal_level": terminal_level,
		"xp": progression_manager.xp if progression_manager else 0,
	})


func _on_aircraft_state_changed(new_state: int) -> void:
	if not hud:
		return
	match new_state:
		RegionalAircraftScript.State.PARKED:
			hud.update_status("Ready at Gate", true)
		RegionalAircraftScript.State.BOARDING:
			hud.update_status("Check-in & Boarding...", false)
		RegionalAircraftScript.State.TAXIING:
			hud.update_status("Taxiing to Runway", false)
		RegionalAircraftScript.State.TAKEOFF:
			hud.update_status("Taking Off!", false)
		RegionalAircraftScript.State.RETURNING:
			hud.update_status("Returning to Stand", false)
