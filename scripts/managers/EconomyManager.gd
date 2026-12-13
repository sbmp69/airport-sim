class_name EconomyManager
extends Node

signal cash_changed(new_cash: int)
signal stats_changed(flights_completed: int, passengers_served: int)

@export var starting_cash: int = 50000

var cash: int = 0
var flights_completed: int = 0
var passengers_served: int = 0


func _ready() -> void:
	cash = starting_cash
	cash_changed.emit(cash)
	stats_changed.emit(flights_completed, passengers_served)


func add_revenue(amount: int) -> void:
	cash += amount
	cash_changed.emit(cash)


func record_flight_completion(passenger_count: int, reward: int) -> void:
	flights_completed += 1
	passengers_served += passenger_count
	add_revenue(reward)
	stats_changed.emit(flights_completed, passengers_served)
