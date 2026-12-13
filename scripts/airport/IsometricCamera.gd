extends Camera3D

@export var pan_speed: float = 0.04
@export var zoom_speed: float = 2.5
@export var min_zoom: float = 15.0
@export var max_zoom: float = 65.0
@export var bounds_x: Vector2 = Vector2(-45.0, 45.0)
@export var bounds_z: Vector2 = Vector2(-45.0, 45.0)

var _dragging: bool = false
var _last_mouse_pos: Vector2 = Vector2.ZERO


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_LEFT or mb.button_index == MOUSE_BUTTON_MIDDLE:
			_dragging = mb.pressed
			_last_mouse_pos = mb.position
		elif mb.button_index == MOUSE_BUTTON_WHEEL_UP and mb.pressed:
			_zoom(-zoom_speed)
		elif mb.button_index == MOUSE_BUTTON_WHEEL_DOWN and mb.pressed:
			_zoom(zoom_speed)
	elif event is InputEventMouseMotion and _dragging:
		var mm := event as InputEventMouseMotion
		var delta: Vector2 = mm.position - _last_mouse_pos
		_last_mouse_pos = mm.position
		_pan(delta)
	elif event is InputEventScreenDrag:
		var sd := event as InputEventScreenDrag
		_pan(sd.relative)


func _pan(delta: Vector2) -> void:
	var right := global_transform.basis.x
	right.y = 0.0
	right = right.normalized()
	var forward := global_transform.basis.z
	forward.y = 0.0
	forward = forward.normalized()

	var move := (-right * delta.x - forward * delta.y) * pan_speed
	global_position.x = clamp(global_position.x + move.x, bounds_x.x, bounds_x.y)
	global_position.z = clamp(global_position.z + move.z, bounds_z.x, bounds_z.y)


func _zoom(amount: float) -> void:
	var forward := -global_transform.basis.z.normalized()
	var next_pos := global_position - forward * amount
	if next_pos.y >= min_zoom and next_pos.y <= max_zoom:
		global_position = next_pos
