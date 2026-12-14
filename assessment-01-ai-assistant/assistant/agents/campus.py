from assistant.models import CampusZone
from assistant.ui import (
    BOLD, GREEN, RED, RESET, YELLOW,
    print_header, print_panel, print_table, progress_bar,
)


class SmartCampusAgent:
    def evaluate_zone(self, zone: CampusZone, eco_mode: bool = False, time_of_day: str = "Day") -> dict:
        occ_ratio = zone.occupancy / max(zone.capacity, 1)
        actions = []

        if zone.occupancy == 0 and not zone.class_scheduled and zone.zone_type in ("Classroom", "Lab"):
            power_state = "OFF (Auto-Shutdown)"
            if zone.devices_currently_on:
                actions.append("Cut idle projector/PC/AC power to eliminate phantom load")
        else:
            power_state = "ON"

        if power_state.startswith("OFF"):
            hvac_action = "OFF"
        elif eco_mode:
            if zone.temperature_c > 26.0:
                hvac_action = "AC ECO (26°C) + High Fan"
                actions.append("Eco-mode active: raised cooling setpoint to 26°C")
            else:
                hvac_action = "Ventilation / Fan Only"
        else:
            if zone.temperature_c > 25.0 and occ_ratio >= 0.5:
                hvac_action = "AC COOL (23°C)"
                actions.append("High occupancy & warm temp: cooling set to 23°C")
            elif zone.temperature_c > 25.0:
                hvac_action = "AC MODERATE (25°C)"
            elif zone.temperature_c < 20.0:
                hvac_action = "HVAC OFF (Natural Ventilation)"
            else:
                hvac_action = "Fan Only (Comfort Range)"

        if zone.occupancy == 0 and not zone.class_scheduled:
            lighting_action = "OFF"
        elif zone.ambient_lux >= 450 and time_of_day == "Day":
            lighting_action = "OFF (Sufficient Daylight)"
            actions.append("Daylight harvesting: artificial lights kept OFF")
        elif zone.ambient_lux >= 250:
            lighting_action = "DIM (50%)"
        else:
            lighting_action = "ON (100%)"

        if occ_ratio >= 0.85:
            crowd_alert = f"HIGH CROWD ({int(occ_ratio * 100)}%) -> Redirect students to alternate quiet zones"
            actions.append("Triggered digital signage crowd-redirect")
        elif occ_ratio == 0 and zone.class_scheduled:
            crowd_alert = "Scheduled class has 0 attendance -> Notify faculty / release room"
            actions.append("Sent unused-room alert")
        else:
            crowd_alert = f"Normal ({int(occ_ratio * 100)}%)"

        efficiency_score = 100
        if zone.occupancy == 0 and not power_state.startswith("OFF") and zone.zone_type in ("Classroom", "Lab"):
            efficiency_score -= 40
        if occ_ratio >= 0.90:
            efficiency_score -= 10

        return {
            "zone": zone.name,
            "type": zone.zone_type,
            "occupancy": f"{zone.occupancy}/{zone.capacity}",
            "power": power_state,
            "hvac": hvac_action,
            "lighting": lighting_action,
            "crowd_status": crowd_alert,
            "efficiency_score": efficiency_score,
            "notes": actions or ["Operating within optimal parameters"],
        }

    def manage_campus(self, zones: list[CampusZone], eco_mode: bool = False, time_of_day: str = "Day") -> dict:
        decisions = [self.evaluate_zone(z, eco_mode=eco_mode, time_of_day=time_of_day) for z in zones]
        avg_efficiency = round(sum(d["efficiency_score"] for d in decisions) / max(len(decisions), 1), 1)
        return {
            "eco_mode": eco_mode,
            "time_of_day": time_of_day,
            "decisions": decisions,
            "campus_efficiency_score": avg_efficiency,
        }


def display_campus_report(report: dict) -> None:
    eco_badge = f"{GREEN}ENABLED{RESET}" if report["eco_mode"] else f"{YELLOW}OFF{RESET}"
    print_panel(
        "Campus Telemetry Overview",
        [
            f"Time of Day : {BOLD}{report['time_of_day']}{RESET}   |   Eco Mode : {eco_badge}",
            f"Campus Efficiency : {progress_bar(report['campus_efficiency_score'])}",
        ],
    )

    rows = []
    for d in report["decisions"]:
        power_badge = f"{RED}{d['power']}{RESET}" if d["power"].startswith("OFF") else f"{GREEN}{d['power']}{RESET}"
        crowd_badge = f"{RED}{d['crowd_status']}{RESET}" if "HIGH" in d["crowd_status"] or "0 attendance" in d["crowd_status"] else d["crowd_status"]
        rows.append([
            f"{BOLD}{d['zone']}{RESET} ({d['type']})",
            d["occupancy"],
            power_badge,
            d["hvac"],
            d["lighting"],
            crowd_badge,
            f"{d['efficiency_score']}/100",
        ])
    print_table(
        ["Zone", "Occ", "Power", "HVAC", "Lighting", "Crowd", "Score"],
        rows,
        title="Zone Control Decisions",
    )

    action_lines = [f"• {d['zone']}: {', '.join(d['notes'])}" for d in report["decisions"]]
    print_panel("Automated Agent Actions", action_lines, color=GREEN)


def run_tests() -> None:
    agent = SmartCampusAgent()

    print_header("App 2: Smart Campus Management AI Agent", "TC1 - Peak Afternoon (Overcrowded Library & Idle Lab)")
    tc1_zones = [
        CampusZone("SJT-301", "Classroom", occupancy=58, capacity=60, temperature_c=28.5, ambient_lux=500, class_scheduled=True),
        CampusZone("PRP-104", "Lab", occupancy=0, capacity=40, temperature_c=24.0, ambient_lux=300, class_scheduled=False, devices_currently_on=True),
        CampusZone("Periyar Central Library", "Library", occupancy=275, capacity=300, temperature_c=26.5, ambient_lux=280, class_scheduled=False),
        CampusZone("Hostel Block A", "Hostel", occupancy=45, capacity=120, temperature_c=27.0, ambient_lux=460, class_scheduled=False),
    ]
    display_campus_report(agent.manage_campus(tc1_zones, eco_mode=False, time_of_day="Day"))

    print_header("App 2: Smart Campus Management AI Agent", "TC2 - Late Night Campus (Low Ambient Light)")
    tc2_zones = [
        CampusZone("SJT-301", "Classroom", occupancy=0, capacity=60, temperature_c=23.0, ambient_lux=10, class_scheduled=False),
        CampusZone("PRP-104", "Lab", occupancy=12, capacity=40, temperature_c=25.5, ambient_lux=120, class_scheduled=True),
        CampusZone("Periyar Central Library", "Library", occupancy=90, capacity=300, temperature_c=24.0, ambient_lux=180, class_scheduled=False),
        CampusZone("Hostel Block A", "Hostel", occupancy=110, capacity=120, temperature_c=28.0, ambient_lux=90, class_scheduled=False),
    ]
    display_campus_report(agent.manage_campus(tc2_zones, eco_mode=False, time_of_day="Night"))

    print_header("App 2: Smart Campus Management AI Agent", "TC3 - Peak Grid Alert (Eco Mode Enabled)")
    tc3_zones = [
        CampusZone("TT-202", "Classroom", occupancy=35, capacity=60, temperature_c=27.5, ambient_lux=400, class_scheduled=True),
        CampusZone("SJT-410", "Lab", occupancy=0, capacity=50, temperature_c=26.0, ambient_lux=500, class_scheduled=True),
        CampusZone("Periyar Central Library", "Library", occupancy=150, capacity=300, temperature_c=26.5, ambient_lux=320, class_scheduled=False),
    ]
    display_campus_report(agent.manage_campus(tc3_zones, eco_mode=True, time_of_day="Day"))


if __name__ == "__main__":
    run_tests()
