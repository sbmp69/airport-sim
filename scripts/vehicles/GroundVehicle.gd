class_name GroundVehicle
extends Node3D

signal service_completed(vehicle: GroundVehicle)

@export var move_speed: float = 5.0
@export var service_duration: float = 1.5

var _home_pos: Vector3 = Vector3.ZERO
var _home_rot: Vector3 = Vector3.ZERO
var _target_pos: Vector3 = Vector3.ZERO
var _state: int = 0 # 0=idle, 1=going, 2=servicing, 3=returning
var _timer: float = 0.0


func _ready() -> void:
	_home_pos = global_position
	_home_rot = global_rotation


func dispatch_to(target: Vector3) -> void:
	if _state != 0:
		return
	_target_pos = target
	_state = 1


func _process(delta: float) -> void:
	match _state:
		1:
			_move_toward(_target_pos, delta, func() -> void:
				_state = 2
				_timer = service_duration
			)
		2:
			_timer -= delta
			if _timer <= 0.0:
				_state = 3
				service_completed.emit(self)
		3:
			_move_toward(_home_pos, delta, func() -> void:
				global_position = _home_pos
				global_rotation = _home_rot
				_state = 0
			)


func _move_toward(dest: Vector3, delta: float, on_arrived: Callable) -> void:
	var to_dest := dest - global_position
	to_dest.y = 0.0
	if to_dest.length() < 0.5:
		on_arrived.call()
		return
	var dir := to_dest.normalized()
	global_position += dir * move_speed * delta
	look_at(global_position + dir, Vector3.UP)
