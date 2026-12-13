class_name AudioManager
extends Node

var is_muted: bool = false


func toggle_mute() -> void:
	is_muted = not is_muted
	AudioServer.set_bus_mute(0, is_muted)
