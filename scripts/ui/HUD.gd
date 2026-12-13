extends Control

signal launch_requested
signal upgrade_requested

@onready var cash_label: Label = $TopBar/HBox/CashLabel
@onready var stats_label: Label = $TopBar/HBox/StatsLabel
@onready var status_label: Label = $TopBar/HBox/StatusLabel
@onready var flight_label: Label = $FlightPanel/VBox/FlightLabel
@onready var launch_button: Button = $BottomBar/LaunchButton
@onready var upgrade_button: Button = $BottomBar/UpgradeButton


func _ready() -> void:
	launch_button.pressed.connect(func() -> void: launch_requested.emit())
	upgrade_button.pressed.connect(func() -> void: upgrade_requested.emit())


func update_cash(amount: int) -> void:
	cash_label.text = "Cash: $%d" % amount


func update_stats(flights: int, passengers: int, net_profit: int) -> void:
	stats_label.text = "Flights: %d | Pax: %d | Net: $%d" % [flights, passengers, net_profit]


func update_status(text: String, can_launch: bool) -> void:
	status_label.text = "Status: %s" % text
	launch_button.disabled = not can_launch


func update_flight_info(flight: Dictionary) -> void:
	if flight.is_empty():
		return
	flight_label.text = "Next: %s -> %s (%d Pax | +$%d)" % [
		flight.get("code", "AE-100"),
		flight.get("city", "Unknown"),
		flight.get("pax", 6),
		flight.get("reward", 2500) - flight.get("cost", 400)
	]


func update_upgrade_button(level: int, cost: int, can_afford: bool) -> void:
	upgrade_button.text = "Upgrade Terminal Lv.%d ($%d)" % [level + 1, cost]
	upgrade_button.disabled = not can_afford
