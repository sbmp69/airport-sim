class_name Passenger
extends Node3D

signal boarded(passenger: Passenger)

@export var move_speed: float = 3.5

var _target_pos: Vector3 = Vector3.ZERO
var _is_moving: bool = false


func walk_to(target: Vector3) -> void:
	_target_pos = target
	_is_moving = true


func _process(delta: float) -> void:
	if not _is_moving:
		return

	var to_target := _target_pos - global_position
	to_target.y = 0.0
	var dist := to_target.length()
	if dist < 0.35:
		_is_moving = false
		boarded.emit(self)
		queue_free()
		return

	var dir := to_target.normalized()
	global_position += dir * move_speed * delta
	look_at(global_position + dir, Vector3.UP)
