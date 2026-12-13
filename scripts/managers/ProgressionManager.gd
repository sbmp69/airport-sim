class_name ProgressionManager
extends Node

signal level_changed(level: int, title: String, xp: int, next_xp: int)
signal achievement_unlocked(title: String, reward: int)

const LEVELS: Array[Dictionary] = [
	{"level": 1, "title": "Small Regional Airport", "xp": 0},
	{"level": 2, "title": "Growing Regional Airport", "xp": 100},
	{"level": 3, "title": "Major Regional Airport", "xp": 250},
	{"level": 4, "title": "Domestic Aviation Hub", "xp": 500},
	{"level": 5, "title": "International Airport", "xp": 900},
	{"level": 6, "title": "Major International Hub", "xp": 1500},
	{"level": 7, "title": "Global Aviation Empire", "xp": 2500},
]

var xp: int = 0
var current_level: int = 1
var _unlocked_achievements: Dictionary = {}


func _ready() -> void:
	_emit_level()


func add_xp(amount: int) -> void:
	xp += amount
	for i in range(LEVELS.size() - 1, -1, -1):
		if xp >= LEVELS[i]["xp"]:
			current_level = LEVELS[i]["level"]
			break
	_emit_level()


func check_flight_achievements(total_flights: int) -> void:
	if total_flights >= 1:
		_unlock("first_flight", "First Takeoff!", 1000)
	if total_flights >= 5:
		_unlock("sky_tycoon", "Sky Tycoon (5 Flights)", 3000)


func check_build_achievements(total_buildings: int) -> void:
	if total_buildings >= 1:
		_unlock("first_build", "Airport Architect", 750)
	if total_buildings >= 3:
		_unlock("master_builder", "Master Builder (3 Buildings)", 2500)


func _unlock(id: String, title: String, reward: int) -> void:
	if _unlocked_achievements.has(id):
		return
	_unlocked_achievements[id] = true
	achievement_unlocked.emit(title, reward)


func _emit_level() -> void:
	var title: String = LEVELS[current_level - 1]["title"]
	var next_xp: int = LEVELS[min(current_level, LEVELS.size() - 1)]["xp"]
	level_changed.emit(current_level, title, xp, next_xp)
