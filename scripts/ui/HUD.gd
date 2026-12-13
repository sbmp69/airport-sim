extends Control

signal launch_requested
signal upgrade_requested
signal build_selected(building_id: String)
signal build_cancelled

@onready var cash_label: Label = $TopBar/HBox/CashLabel
@onready var stats_label: Label = $TopBar/HBox/StatsLabel
@onready var status_label: Label = $TopBar/HBox/StatusLabel
@onready var flight_label: Label = $FlightPanel/VBox/FlightLabel
@onready var launch_button: Button = $BottomBar/LaunchButton
@onready var upgrade_button: Button = $BottomBar/UpgradeButton
@onready var build_button: Button = $BottomBar/BuildButton
@onready var build_menu: PanelContainer = $BuildMenu
@onready var build_list: HBoxContainer = $BuildMenu/VBox/BuildList
@onready var build_hint: Label = $BuildHint


func _ready() -> void:
	launch_button.pressed.connect(func() -> void: launch_requested.emit())
	upgrade_button.pressed.connect(func() -> void: upgrade_requested.emit())
	build_button.pressed.connect(_toggle_build_menu)
	build_menu.visible = false
	build_hint.visible = false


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
	flight_label.text = "Next: %s -> %s [%s] (%d Pax | +$%d)" % [
		flight.get("code", "AE-100"),
		flight.get("city", "Unknown"),
		flight.get("aircraft", "Regional"),
		flight.get("pax", 6),
		flight.get("reward", 2500) - flight.get("cost", 400)
	]


func update_upgrade_button(level: int, cost: int, can_afford: bool) -> void:
	upgrade_button.text = "Upgrade Terminal Lv.%d ($%d)" % [level + 1, cost]
	upgrade_button.disabled = not can_afford


func populate_build_menu(catalog: Array[Dictionary]) -> void:
	for child in build_list.get_children():
		child.queue_free()
	for item in catalog:
		var btn := Button.new()
		btn.custom_minimum_size = Vector2(150, 54)
		btn.text = "%s\n$%d" % [item["name"], item["cost"]]
		var id: String = item["id"]
		btn.pressed.connect(func() -> void:
			build_menu.visible = false
			build_selected.emit(id)
		)
		build_list.add_child(btn)


func set_build_mode(active: bool, building_name: String) -> void:
	build_hint.visible = active
	if active:
		build_hint.text = "Placing: %s | Click to Place | R: Rotate | Esc: Cancel" % building_name


func _toggle_build_menu() -> void:
	build_menu.visible = not build_menu.visible
