class_name EconomyManager
extends Node

signal cash_changed(new_cash: int)
signal stats_changed(flights_completed: int, passengers_served: int, net_profit: int)

@export var starting_cash: int = 50000

var cash: int = 0
var flights_completed: int = 0
var passengers_served: int = 0
var total_revenue: int = 0
var total_expenses: int = 0


func _ready() -> void:
	cash = starting_cash
	cash_changed.emit(cash)
	stats_changed.emit(flights_completed, passengers_served, 0)


func can_afford(amount: int) -> bool:
	return cash >= amount


func spend(amount: int) -> bool:
	if not can_afford(amount):
		return false
	cash -= amount
	total_expenses += amount
	cash_changed.emit(cash)
	stats_changed.emit(flights_completed, passengers_served, total_revenue - total_expenses)
	return true


func add_revenue(amount: int) -> void:
	cash += amount
	total_revenue += amount
	cash_changed.emit(cash)


func record_flight_completion(passenger_count: int, reward: int, operating_cost: int) -> void:
	flights_completed += 1
	passengers_served += passenger_count
	total_revenue += reward
	total_expenses += operating_cost
	cash += (reward - operating_cost)
	cash_changed.emit(cash)
	stats_changed.emit(flights_completed, passengers_served, total_revenue - total_expenses)
