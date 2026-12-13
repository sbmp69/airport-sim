class_name FlightManager
extends Node

signal schedule_updated(current_flight: Dictionary)

const DESTINATIONS: Array[Dictionary] = [
	{"code": "AE-101", "city": "London (LHR)", "aircraft": "Regional Turboprop", "pax": 8, "reward": 3200, "cost": 450},
	{"code": "AE-204", "city": "Dubai (DXB)", "aircraft": "Regional Jet", "pax": 10, "reward": 4100, "cost": 600},
	{"code": "AE-309", "city": "Tokyo (HND)", "aircraft": "Narrowbody", "pax": 12, "reward": 5000, "cost": 750},
	{"code": "AE-412", "city": "New York (JFK)", "aircraft": "Widebody", "pax": 14, "reward": 6200, "cost": 950},
]

var _index: int = 0
var current_flight: Dictionary = {}


func _ready() -> void:
	_select_next_flight()


func get_current_flight() -> Dictionary:
	return current_flight


func advance_schedule() -> void:
	_index = (_index + 1) % DESTINATIONS.size()
	_select_next_flight()


func _select_next_flight() -> void:
	current_flight = DESTINATIONS[_index].duplicate()
	schedule_updated.emit(current_flight)
