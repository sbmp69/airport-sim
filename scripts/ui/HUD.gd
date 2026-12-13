extends Control

signal launch_requested

@onready var cash_label: Label = $TopBar/HBox/CashLabel
@onready var stats_label: Label = $TopBar/HBox/StatsLabel
@onready var status_label: Label = $TopBar/HBox/StatusLabel
@onready var launch_button: Button = $BottomBar/LaunchButton


func _ready() -> void:
	launch_button.pressed.connect(func() -> void: launch_requested.emit())


func update_cash(amount: int) -> void:
	cash_label.text = "Cash: $%d" % amount


func update_stats(flights: int, passengers: int) -> void:
	stats_label.text = "Flights: %d | Pax: %d" % [flights, passengers]


func update_status(text: String, can_launch: bool) -> void:
	status_label.text = "Status: %s" % text
	launch_button.disabled = not can_launch
