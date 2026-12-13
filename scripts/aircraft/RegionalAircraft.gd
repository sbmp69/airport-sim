class_name RegionalAircraft
extends Node3D

enum State { PARKED, BOARDING, TAXIING, TAKEOFF, RETURNING }

signal state_changed(new_state: State)
signal flight_completed(passenger_count: int, reward: int)

@export var taxi_speed: float = 7.0
@export var takeoff_speed: float = 22.0
@export var base_reward: int = 2500
@export var reward_per_passenger: int = 150
@export var max_passengers: int = 12

var current_state: State = State.PARKED
var boarded_passengers: int = 0
var _waypoints: Array[Vector3] = []
var _waypoint_idx: int = 0
var _stand_position: Vector3 = Vector3.ZERO
var _stand_rotation: Vector3 = Vector3.ZERO


func _ready() -> void:
	_stand_position = global_position
	_stand_rotation = global_rotation
	_set_state(State.PARKED)


func start_boarding() -> void:
	if current_state == State.PARKED:
		boarded_passengers = 0
		_set_state(State.BOARDING)


func add_passenger() -> void:
	boarded_passengers += 1


func launch_flight(taxi_waypoints: Array[Vector3]) -> void:
	if current_state != State.PARKED and current_state != State.BOARDING:
		return
	_waypoints = taxi_waypoints
	_waypoint_idx = 0
	_set_state(State.TAXIING)


func _process(delta: float) -> void:
	match current_state:
		State.TAXIING:
			_process_taxi(delta)
		State.TAKEOFF:
			_process_takeoff(delta)
		State.RETURNING:
			_process_return(delta)


func _process_taxi(delta: float) -> void:
	if _waypoint_idx >= _waypoints.size():
		_set_state(State.TAKEOFF)
		return

	var target := _waypoints[_waypoint_idx]
	var to_target := target - global_position
	to_target.y = 0.0
	if to_target.length() < 0.6:
		_waypoint_idx += 1
		return

	var dir := to_target.normalized()
	global_position += dir * taxi_speed * delta
	look_at(global_position + dir, Vector3.UP)


func _process_takeoff(delta: float) -> void:
	var forward := -global_transform.basis.z.normalized()
	global_position += (forward * takeoff_speed + Vector3.UP * 5.5) * delta
	if global_position.y > 22.0:
		var reward := base_reward + boarded_passengers * reward_per_passenger
		flight_completed.emit(boarded_passengers, reward)
		_set_state(State.RETURNING)


func _process_return(delta: float) -> void:
	var to_stand := _stand_position - global_position
	if to_stand.length() < 1.0:
		global_position = _stand_position
		global_rotation = _stand_rotation
		boarded_passengers = 0
		_set_state(State.PARKED)
		return
	var dir := to_stand.normalized()
	global_position += dir * (takeoff_speed * 0.8) * delta
	look_at(global_position + dir, Vector3.UP)


func _set_state(new_state: State) -> void:
	current_state = new_state
	state_changed.emit(new_state)
