class_name Passenger
extends Node3D

signal boarded(passenger: Passenger)

@export var move_speed: float = 3.8

var _path: Array[Vector3] = []
var _path_idx: int = 0
var _is_moving: bool = false


func walk_path(points: Array[Vector3]) -> void:
	_path = points
	_path_idx = 0
	_is_moving = _path.size() > 0


func walk_to(target: Vector3) -> void:
	walk_path([target])


func _process(delta: float) -> void:
	if not _is_moving or _path_idx >= _path.size():
		return

	var target := _path[_path_idx]
	var to_target := target - global_position
	to_target.y = 0.0
	if to_target.length() < 0.4:
		_path_idx += 1
		if _path_idx >= _path.size():
			_is_moving = false
			boarded.emit(self)
			queue_free()
		return

	var dir := to_target.normalized()
	global_position += dir * move_speed * delta
	look_at(global_position + dir, Vector3.UP)
