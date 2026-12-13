class_name ConstructionManager
extends Node

signal build_mode_changed(active: bool, building_name: String)
signal building_placed(building_id: String, cost: int, bonus_per_flight: int, cost_reduction: int)

const CATALOG: Array[Dictionary] = [
	{
		"id": "coffee_shop",
		"name": "Coffee Shop",
		"cost": 4000,
		"bonus": 350,
		"cost_reduction": 0,
		"scene": "res://assets/models/batch04/Comm_Coffee_Shop.glb",
	},
	{
		"id": "duty_free",
		"name": "Duty-Free Shop",
		"cost": 8500,
		"bonus": 750,
		"cost_reduction": 0,
		"scene": "res://assets/models/batch04/Comm_Duty_Free_Shop.glb",
	},
	{
		"id": "fuel_depot",
		"name": "Fuel Depot",
		"cost": 10000,
		"bonus": 0,
		"cost_reduction": 150,
		"scene": "res://assets/models/batch04/Bldg_Fuel_Depot.glb",
	},
	{
		"id": "fire_station",
		"name": "Fire Station",
		"cost": 12000,
		"bonus": 500,
		"cost_reduction": 0,
		"scene": "res://assets/models/batch04/Bldg_Fire_Station.glb",
	},
	{
		"id": "hangar",
		"name": "Aircraft Hangar",
		"cost": 15000,
		"bonus": 1200,
		"cost_reduction": 0,
		"scene": "res://assets/models/batch04/Bldg_Aircraft_Hangar.glb",
	},
]

@export var camera: Camera3D
@export var economy: Node
@export var grid_size: float = 6.0

var _selected: Dictionary = {}
var _preview_node: Node3D = null
var _rotation_deg: float = 0.0
var _occupied_cells: Dictionary = {}


func start_build(building_id: String) -> void:
	cancel_build()
	for item in CATALOG:
		if item["id"] == building_id:
			_selected = item
			break
	if _selected.is_empty():
		return

	var packed := load(_selected["scene"]) as PackedScene
	if packed:
		_preview_node = packed.instantiate() as Node3D
		get_parent().add_child(_preview_node)
		_preview_node.rotation_degrees.y = _rotation_deg
		build_mode_changed.emit(true, _selected["name"])


func cancel_build() -> void:
	if _preview_node:
		_preview_node.queue_free()
		_preview_node = null
	_selected = {}
	build_mode_changed.emit(false, "")


func rotate_preview() -> void:
	_rotation_deg = fmod(_rotation_deg + 90.0, 360.0)
	if _preview_node:
		_preview_node.rotation_degrees.y = _rotation_deg


func _unhandled_input(event: InputEvent) -> void:
	if _selected.is_empty() or not _preview_node or not camera:
		return

	if event is InputEventKey and event.pressed:
		if event.keycode == KEY_R:
			rotate_preview()
		elif event.keycode == KEY_ESCAPE:
			cancel_build()
		return

	if event is InputEventMouseMotion:
		var pos := _raycast_ground(event.position)
		if pos != Vector3.INF:
			_preview_node.global_position = _snap_to_grid(pos)

	elif event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		var pos := _raycast_ground(event.position)
		if pos != Vector3.INF:
			_try_place(_snap_to_grid(pos))


func _raycast_ground(screen_pos: Vector2) -> Vector3:
	var origin := camera.project_ray_origin(screen_pos)
	var dir := camera.project_ray_normal(screen_pos)
	if abs(dir.y) < 0.001:
		return Vector3.INF
	var t := -origin.y / dir.y
	if t < 0.0:
		return Vector3.INF
	return origin + dir * t


func _snap_to_grid(pos: Vector3) -> Vector3:
	return Vector3(
		round(pos.x / grid_size) * grid_size,
		0.0,
		round(pos.z / grid_size) * grid_size
	)


func _try_place(snapped_pos: Vector3) -> void:
	var cell := Vector2i(int(round(snapped_pos.x / grid_size)), int(round(snapped_pos.z / grid_size)))
	if _occupied_cells.has(cell):
		return
	var cost: int = _selected["cost"]
	if economy and not economy.spend(cost):
		return

	_occupied_cells[cell] = true
	var placed := _preview_node
	_preview_node = null
	placed.global_position = snapped_pos
	building_placed.emit(_selected["id"], cost, _selected["bonus"], _selected["cost_reduction"])
	_selected = {}
	build_mode_changed.emit(false, "")
