class_name DayNightManager
extends Node

@export var sun: DirectionalLight3D
@export var world_env: WorldEnvironment

var is_night: bool = false


func toggle_day_night() -> void:
	is_night = not is_night
	_apply_lighting()


func _apply_lighting() -> void:
	if sun:
		sun.light_energy = 0.25 if is_night else 1.0
		sun.light_color = Color(0.55, 0.7, 1.0) if is_night else Color(1.0, 0.98, 0.94)
	if world_env and world_env.environment and world_env.environment.sky:
		var mat := world_env.environment.sky.sky_material as ProceduralSkyMaterial
		if mat:
			if is_night:
				mat.sky_top_color = Color(0.04, 0.07, 0.16, 1)
				mat.sky_horizon_color = Color(0.1, 0.15, 0.28, 1)
			else:
				mat.sky_top_color = Color(0.24, 0.56, 0.92, 1)
				mat.sky_horizon_color = Color(0.75, 0.88, 0.98, 1)
