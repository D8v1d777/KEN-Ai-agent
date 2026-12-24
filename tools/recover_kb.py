"""
Recover + extend knowledge/kb.py.

Restores the gaming (10) and india (10) sourced KB records that were in the
working tree but not committed, then adds 5 new consumer-relevant records.
Every record cites existing source IDs from TRAINING_SOURCES.md.

Run from the ken/ dir. Idempotent: skips records already present.
"""

from pathlib import Path

KB_PATH = Path("knowledge/kb.py")
ENC = "utf-8"


def has(text: str, record_id: str) -> bool:
    return f'"record_id": "{record_id}",' in text


GAMING_DOMAIN = '''    "gaming": [
        {
            "record_id": "GAM-PS4-PULSING-BLUE-LIGHT",
            "domain": "gaming",
            "code": "ps4-pulsing-blue-light",
            "title": "PS4 pulsing blue light then shuts off (blue line of death)",
            "description": "PS4 power light pulses blue, then the console turns off; no picture on the TV and controllers won't connect.",
            "likely_cause": "Power supply failure, faulty HDMI port or cable, corrupted system software, or overheating triggering a thermal shutdown. A known PlayStation symptom often traced to the power supply or HDMI/APU area after a power event.",
            "recommended_action": "Power cycle the console (hold the power button until it is fully off, unplug the power cable for at least one minute, then plug it back in and restart); reseat the HDMI cable at both ends and try a different HDMI port and cable; boot into Safe Mode and choose Rebuild Database; if the blue pulse and shutdown repeat, the power supply or motherboard needs professional service.",
            "symptom_signals": ["pulsing blue", "blue light pulses", "blue line of death", "won't turn on", "no picture", "controllers won't connect", "power cable", "hdmi port", "power light", "turns off"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-XBOX-POWER-BRICK-ORANGE",
            "domain": "gaming",
            "code": "xbox-power-brick-orange-light",
            "title": "Xbox One won't turn on, power supply brick orange or off",
            "description": "Xbox One console does not power on; the external power supply brick shows an orange light or no light at all.",
            "likely_cause": "Power supply fault, power brick not fully seated, dead outlet, or a power surge after an outage.",
            "recommended_action": "Unplug the power supply from both the console and the wall outlet, wait at least 10 seconds, plug it back into the wall first (brick light should turn white or solid orange), then reconnect to the console; try a different wall outlet; if the brick light stays off or flashes orange, replace the power supply.",
            "source_ids": ["VEND-MICROSOFT-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-NINTENDO-SWITCH-WONT-CHARGE",
            "domain": "gaming",
            "code": "switch-wont-charge-or-turn-on",
            "title": "Nintendo Switch won't charge or turn on",
            "description": "Nintendo Switch shows no charging light and won't turn on after being stored or used with a third-party charger.",
            "likely_cause": "Debris in the USB-C charging port, a faulty or non-Nintendo AC adapter, or a deeply drained battery that needs sustained charging.",
            "recommended_action": "Power off and gently clean the charging port; use the official Nintendo AC adapter (third-party chargers can damage the charging IC); charge for at least 30 minutes before trying to turn it on; hold the power button for 12 seconds, then press power again to force a restart.",
            "symptom_signals": ["switch won't charge", "won't turn on", "no charging light", "usb-c port", "third-party charger"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-NINTENDO-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-JOYCON-DRIFT",
            "domain": "gaming",
            "code": "joycon-analog-drift",
            "title": "Nintendo Switch Joy-Con drift (stick moves by itself)",
            "description": "Joy-Con analog stick registers movement without being touched, causing the character or cursor to drift.",
            "likely_cause": "Analog stick wear, dust or debris under the stick, or calibration drift.",
            "recommended_action": "Recalibrate the control sticks in System Settings; clean around the base of the stick with compressed air; update the controller firmware; if drift persists, the analog stick module needs replacement (known Nintendo repair program).",
            "symptom_signals": ["joy-con drift", "drifting", "moves by itself", "analog stick", "controller drift"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-NINTENDO-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-PS5-SAFE-MODE-LOOP",
            "domain": "gaming",
            "code": "ps5-safe-mode-loop",
            "title": "PS5 stuck in Safe Mode or won't boot past Safe Mode",
            "description": "PS5 boots only into Safe Mode, repeats Safe Mode on restart, or won't start the system software after a power outage or interrupted update.",
            "likely_cause": "Corrupted system software, an interrupted system update, or a storage/SSD issue preventing normal boot.",
            "recommended_action": "In Safe Mode, choose Rebuild Database first (does not delete user data); if that fails, choose Update System Software and download the update via USB from PlayStation support on another device; avoid Initialize/Reset options unless data loss is acceptable.",
            "symptom_signals": ["safe mode", "safe mode loop", "won't boot", "system software corrupted", "power outage"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-CONSOLE-OVERHEATING-SHUTDOWN",
            "domain": "gaming",
            "code": "console-overheating-shutdown",
            "title": "Console overheats, loud fan, shuts down during play",
            "description": "Game console fan runs loudly, the console feels hot, and it shuts itself down during or shortly after gameplay.",
            "likely_cause": "Blocked vents, dust buildup inside the console, or insufficient airflow space around the console (e.g., inside a TV cabinet or on carpet).",
            "recommended_action": "Move the console to an open, hard surface with at least 10 cm of space around all vents; never place it on carpet or inside an enclosed cabinet; clean dust from vents with compressed air; check the fan spins; avoid long sessions in hot rooms.",
            "source_ids": ["REG-CPSC", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-CONSOLE-NO-TV-OUTPUT",
            "domain": "gaming",
            "code": "console-no-tv-output-black-screen",
            "title": "Console on but no picture on TV (black screen)",
            "description": "Console appears to be on but the TV shows no signal or a black screen.",
            "likely_cause": "TV on the wrong input, loose or faulty HDMI cable/port, or an HDCP handshake failure between console and TV.",
            "recommended_action": "Switch the TV to the correct HDMI input; reseat the HDMI cable at both ends; try a different HDMI port and a different HDMI cable; power cycle both the TV and console; change HDCP/HDMI output settings in Safe Mode if the console has them.",
            "source_ids": ["STD-HDMI-ORG", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-CONTROLLER-WONT-PAIR",
            "domain": "gaming",
            "code": "controller-wont-pair-sync",
            "title": "Controller won't sync or pair with console",
            "description": "Game controller is not detected by the console and won't connect wirelessly.",
            "likely_cause": "Controller not in pairing mode, dead or low batteries, Bluetooth interference, or outdated controller firmware.",
            "recommended_action": "Pair the controller with a USB cable or press the console's pair button while holding the controller pair button; replace or charge controller batteries; move wireless routers and other Bluetooth devices away; update controller firmware via the console.",
            "source_ids": ["VEND-SONY-SUPPORT", "VEND-MICROSOFT-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-CONSOLE-EJECTS-DISC",
            "domain": "gaming",
            "code": "console-ejects-disc-beeps",
            "title": "Console ejects the disc and beeps repeatedly",
            "description": "Console ejects a disc on its own, beeps, or the eject button triggers without being pressed.",
            "likely_cause": "Faulty eject button or eject sensor, a loose rubber foot pressing the eject button (known PS4 issue), or a dirty or damaged disc sensor.",
            "recommended_action": "Check the eject button is not stuck; remove and reseat the console's rubber feet (a displaced foot under the eject button can trigger it); clean the disc slot and sensor; power cycle the console; try ejecting with no disc inserted to see if it still beeps.",
            "source_ids": ["VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "GAM-CONSOLE-WONT-READ-DISC",
            "domain": "gaming",
            "code": "console-wont-read-disc",
            "title": "Console won't read game discs",
            "description": "Console accepts a disc but does not recognize the game, or keeps spinning and ejecting it.",
            "likely_cause": "Dirty or scratched disc, dirty laser lens, or a failing disc drive mechanism.",
            "recommended_action": "Clean the disc with a soft cloth from center to edge; try a different disc to isolate the drive; clean the lens with a lens-cleaning disc; if only one disc fails, replace the disc; if all discs fail, the drive needs service.",
            "source_ids": ["REPAIR-IFIXIT", "VEND-SONY-SUPPORT"],
        },
    ]
'''

INDIA_DOMAIN = '''    "india": [
        {
            "record_id": "IN-VOLTAGE-230V-COMPAT",
            "domain": "india",
            "code": "230v-charger-incompatible",
            "title": "Charger/appliance not rated for India 230 V supply",
            "description": "Device charger marked 110-120 V only is plugged into an Indian 230 V outlet.",
            "likely_cause": "India nominal supply is 230 V / 50 Hz (BIS/CEA standard). A 110 V-only charger will overheat or fail on Indian mains.",
            "recommended_action": "Check the charger's input rating; if it says 110-120 V only, do not plug into Indian mains -- use a 230 V-compatible charger or a step-down converter rated for the device's wattage.",
            "signal_match_mode": "any",
            "symptom_signals": ["230v", "220v", "india", "charger", "burnt", "smoke", "plug", "outlet", "mains"],
            "source_ids": ["REG-BIS", "REG-CEA", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-PLUG-TYPE-MISMATCH",
            "domain": "india",
            "code": "plug-wont-fit-india",
            "title": "Plug does not fit Indian socket (Type C/D/M)",
            "description": "Device plug will not seat in the wall socket.",
            "likely_cause": "India uses plug types C (5 A), D (5 A), and M (15 A). A US/Type-A or UK/Type-B plug will not fit an Indian socket.",
            "recommended_action": "Identify the socket type; use a BIS-compliant adapter or replace the plug/cord. Do not force a misfit plug -- arcing can damage the socket and device.",
            "signal_match_mode": "any",
            "symptom_signals": ["plug", "socket", "won't fit", "type c", "type d", "type m", "adapter", "india"],
            "source_ids": ["REG-BIS", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-VOLTAGE-FLUCTUATION-STABILIZER",
            "domain": "india",
            "code": "voltage-fluctuation-india",
            "title": "Voltage fluctuation / stabilizer tripping",
            "description": "Lights dim, appliances restart, or the stabilizer clicks repeatedly.",
            "likely_cause": "Indian grid often sees voltage fluctuations and load shedding; sensitive electronics need a stabilizer or UPS.",
            "recommended_action": "Use a voltage stabilizer rated for the appliance; connect PCs/TVs to a UPS; avoid running high-wattage appliances on thin wiring during low-voltage periods.",
            "signal_match_mode": "any",
            "symptom_signals": ["voltage", "fluctuation", "stabilizer", "load shedding", "power cut", "lights dim", "restart", "india"],
            "source_ids": ["REG-CEA", "REG-BIS", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-INVERTER-UPS-NOT-CHARGING",
            "domain": "india",
            "code": "inverter-ups-not-charging",
            "title": "Home inverter / UPS not charging battery",
            "description": "Inverter or UPS runs on battery but does not recharge it when mains returns.",
            "likely_cause": "Mains voltage outside the inverter's charging window, blown fuse, or battery needing water top-up (common with Indian power cuts).",
            "recommended_action": "Check mains voltage with a multimeter; confirm the inverter's input voltage range covers Indian 230 V +/- fluctuation; check fuses; top up battery water if applicable; test with a known-good battery.",
            "signal_match_mode": "any",
            "symptom_signals": ["inverter", "ups", "battery", "not charging", "power cut", "mains", "india"],
            "source_ids": ["REG-CEA", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-PHONE-NO-NETWORK-BANDS",
            "domain": "india",
            "code": "no-network-india-bands",
            "title": "Phone shows no network in India (missing 4G/5G bands)",
            "description": "Phone imported from another region shows 'No service' or no 4G/LTE in India.",
            "likely_cause": "Indian carriers use 4G bands 3/5/40/41 and 5G n78/n258. A phone lacking these bands cannot connect to Jio/Airtel/Vi.",
            "recommended_action": "Confirm the phone supports Indian bands (3/5/40/41, 5G n78/n258); check SIM is active per TRAI norms; try the SIM in another phone to isolate handset vs. SIM.",
            "signal_match_mode": "any",
            "symptom_signals": ["no network", "no service", "jio", "airtel", "vi", "vodafone", "bsnl", "4g", "lte", "sim", "india"],
            "source_ids": ["REG-TRAI", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-WIFI-CONCRETE-WALLS",
            "domain": "india",
            "code": "wifi-weak-concrete-walls",
            "title": "Wi-Fi signal weak through concrete walls",
            "description": "Router in one room, devices in another room get no or weak signal.",
            "likely_cause": "Indian apartments commonly use reinforced concrete walls that attenuate Wi-Fi severely; 5 GHz is worse than 2.4 GHz here.",
            "recommended_action": "Place the router in a central, open spot; prefer 2.4 GHz for range through concrete; add a Wi-Fi extender or mesh on 2.4 GHz; avoid placing the router inside a closed cabinet.",
            "signal_match_mode": "any",
            "symptom_signals": ["wifi", "weak signal", "no internet", "concrete", "wall", "room", "2.4 ghz", "5 ghz", "extender", "india"],
            "source_ids": ["STD-IEEE-802-11", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-AC-NOT-COOLING-HEAT",
            "domain": "india",
            "code": "ac-not-cooling-45c",
            "title": "Air conditioner not cooling in 40-45 C heat",
            "description": "AC runs but the room does not cool during peak summer.",
            "likely_cause": "High outdoor temperature (40-45 C), dirty filters/coils, low refrigerant, or undersized tonnage for the room.",
            "recommended_action": "Clean filters and outdoor unit; check for refrigerant leak; close curtains during peak sun; confirm the AC tonnage matches room size; service if the compressor does not engage.",
            "signal_match_mode": "any",
            "symptom_signals": ["ac", "air conditioner", "not cooling", "hot", "45", "celsius", "summer", "filter", "refrigerant", "india"],
            "source_ids": ["REG-BIS", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-MONSOON-WATER-DAMAGE",
            "domain": "india",
            "code": "monsoon-water-damage",
            "title": "Water damage after monsoon rains",
            "description": "Phone/laptop exposed to heavy rain or flooding during monsoon.",
            "likely_cause": "Liquid ingress causing short circuits or corrosion; common in Indian monsoon conditions.",
            "recommended_action": "Power off immediately; do not charge; dry the exterior; do not use rice; place in a dry area with silica gel; seek professional cleaning for internal corrosion.",
            "signal_match_mode": "any",
            "symptom_signals": ["water", "rain", "monsoon", "wet", "liquid", "flood", "won't turn on", "short", "india"],
            "source_ids": ["REG-CPSC", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "IN-DUST-FAN-OVERHEAT",
            "domain": "india",
            "code": "dust-clogged-fan-overheat",
            "title": "Dust-clogged fan causing overheating",
            "description": "Laptop/desktop gets hot, fan loud, shuts down under load.",
            "likely_cause": "Dusty Indian air clogs fans and heatsinks; combined with high ambient temperature this causes thermal throttling/shutdown.",
            "recommended_action": "Clean dust from vents and fan with compressed air; ensure the fan spins; use the device on a hard flat surface (not a bed/sofa); avoid hot rooms; reapply thermal paste if old.",
            "signal_match_mode": "any",
            "symptom_signals": ["dust", "overheat", "fan", "loud", "shut down", "laptop", "desktop", "thermal", "india"],
            "source_ids": ["REPAIR-IFIXIT", "FORUM-TECHSPOT"],
        },
        {
            "record_id": "IN-SIM-TRAI-PORTING",
            "domain": "india",
            "code": "sim-not-working-trai",
            "title": "SIM not working / porting issue (TRAI)",
            "description": "SIM shows no service or porting request stuck.",
            "likely_cause": "SIM not activated, porting request under TRAI rules not completed, or device SIM slot fault.",
            "recommended_action": "Confirm the SIM is activated and KYC-complete per TRAI; check porting status with the carrier; try the SIM in another phone; clean the SIM and tray.",
            "signal_match_mode": "any",
            "symptom_signals": ["sim", "no service", "porting", "jio", "airtel", "vi", "bsnl", "trai", "india"],
            "source_ids": ["REG-TRAI", "REPAIR-IFIXIT"],
        },
    ]
'''

NET_RECORDS = '''        {
            "record_id": "NET-ISP-OUTAGE",
            "domain": "networking",
            "code": "isp-outage-no-internet",
            "title": "No internet on all devices (ISP outage)",
            "description": "Every device in the home loses internet at once; Wi-Fi is connected but nothing loads.",
            "likely_cause": "ISP service outage, modem loss of sync, or an account/suspension issue.",
            "recommended_action": "Check the ISP's outage page or account status; power cycle the modem and router; check the coaxial or DSL cable; contact the ISP if the outage persists.",
            "symptom_signals": ["no internet", "all devices", "isp", "outage", "modem", "nothing loads"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-ARRIS", "VEND-MOTOROLA", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "NET-WIFI-SLOW-SPEED",
            "domain": "networking",
            "code": "wifi-slow-internet-speed",
            "title": "Wi-Fi connected but internet is slow",
            "description": "Device shows Wi-Fi connected but web pages and videos load slowly or buffer.",
            "likely_cause": "Weak signal, channel congestion, too many devices, ISP speed below plan, or router overload.",
            "recommended_action": "Move closer to the router; restart the router; run a speed test near the router; disconnect idle devices; switch to 5 GHz if close or 2.4 GHz if far; contact the ISP if speeds stay below plan.",
            "symptom_signals": ["slow", "buffering", "lag", "speed", "wifi", "internet"],
            "signal_match_mode": "any",
            "source_ids": ["STD-IEEE-802-11", "REPAIR-IFIXIT"],
        },
'''

PHONE_RECORDS = '''        {
            "record_id": "PHONE-APP-CRASH-LOOP",
            "domain": "phone",
            "code": "apps-crashing-closing",
            "title": "Apps crash or close by themselves",
            "description": "Apps open then immediately close, or crash repeatedly when used.",
            "likely_cause": "Outdated app, low storage, corrupted app data, or the OS needs updating.",
            "recommended_action": "Restart the phone; update the app and the OS; clear the app cache/storage; free up storage space; reinstall the app if it keeps crashing.",
            "symptom_signals": ["app", "crash", "closing", "force close", "freeze", "phone"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-APPLE-SUPPORT", "VEND-GOOGLE-SUPPORT", "REPAIR-IFIXIT"],
        },
        {
            "record_id": "PHONE-SCREEN-FREEZING",
            "domain": "phone",
            "code": "screen-freeze-unresponsive",
            "title": "Phone screen freezes or becomes unresponsive",
            "description": "Screen does not respond to touch or the phone is frozen.",
            "likely_cause": "Overheating, low storage, a rogue app, or the phone needs a restart.",
            "recommended_action": "Force restart the phone; close unused apps; free up storage; let the phone cool down; update the OS; if it keeps freezing, back up data and factory reset.",
            "symptom_signals": ["freeze", "frozen", "unresponsive", "touch", "screen", "phone"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-SAMSUNG-SUPPORT", "REPAIR-IFIXIT"],
        },
'''

POWER_RECORDS = '''        {
            "record_id": "POWER-SMART-PLUG-OFFLINE",
            "domain": "power",
            "code": "smart-plug-offline",
            "title": "Smart plug or smart device offline",
            "description": "Smart plug, bulb, or other smart home device shows offline in its app.",
            "likely_cause": "Wi-Fi connection lost, router on the wrong band (5 GHz only), device unplugged, or a cloud service outage.",
            "recommended_action": "Power cycle the smart device; confirm Wi-Fi is 2.4 GHz (many smart devices need 2.4 GHz); move the device closer to the router; re-add the device in its app; check for a router or ISP outage.",
            "symptom_signals": ["smart plug", "offline", "smart home", "wifi", "bulb", "iot"],
            "signal_match_mode": "any",
            "source_ids": ["VEND-GOOGLE-SUPPORT", "REPAIR-IFIXIT", "STD-ZIGBEE"],
        },
'''


def insert_after_record(text: str, anchor_record_id: str, new_records: str) -> str:
    """Insert new_records right after the record whose record_id is anchor."""
    anchor_line = f'"record_id": "{anchor_record_id}",'
    lines = text.split("\n")
    anchor_idx = None
    for i, line in enumerate(lines):
        if anchor_line in line:
            anchor_idx = i
            break
    if anchor_idx is None:
        raise SystemExit(f"Anchor record {anchor_record_id} not found")
    # Find the record-closing line "        }," after the anchor.
    close_idx = None
    for j in range(anchor_idx + 1, len(lines)):
        if lines[j].strip() == "},":
            close_idx = j
            break
    if close_idx is None:
        raise SystemExit(f"Record close not found after {anchor_record_id}")
    # Insert right AFTER the closing line of the anchor record.
    insert_at = close_idx + 1
    new_lines = lines[:insert_at] + [new_records.rstrip("\n")] + lines[insert_at:]
    return "\n".join(new_lines)


def append_domain(text: str, domain_block: str) -> str:
    """Append a domain block before the KB dict's closing '}', adding the
    required comma after the previous domain's closing ']'."""
    idx = text.rstrip("\n").rfind("\n}")
    if idx == -1:
        raise SystemExit("Could not find KB dict closing brace")
    # text ends with ...    ]\n}  (last domain close + KB close).
    # We need: ...    ],\n<domain>,\n<domain>,\n}
    return text[:idx] + ",\n" + domain_block.rstrip("\n") + text[idx:]


def main() -> None:
    text = KB_PATH.read_text(encoding=ENC)

    added = []

    # Re-add gaming domain (was uncommitted, lost to git checkout).
    if not has(text, "GAM-PS4-PULSING-BLUE-LIGHT"):
        text = append_domain(text, GAMING_DOMAIN)
        added.append("gaming domain (10 records)")

    # Re-add india domain.
    if not has(text, "IN-VOLTAGE-230V-COMPAT"):
        text = append_domain(text, INDIA_DOMAIN)
        added.append("india domain (10 records)")

    # New consumer records (insert within existing domain lists).
    if not has(text, "NET-ISP-OUTAGE"):
        text = insert_after_record(text, "NET-LAPTOP-NAS-VPN-IPV6", NET_RECORDS)
        added.append("NET-ISP-OUTAGE, NET-WIFI-SLOW-SPEED")
    if not has(text, "PHONE-APP-CRASH-LOOP"):
        text = insert_after_record(text, "PHONE-CHARGING-PORT-DAMAGED", PHONE_RECORDS)
        added.append("PHONE-APP-CRASH-LOOP, PHONE-SCREEN-FREEZING")
    if not has(text, "POWER-SMART-PLUG-OFFLINE"):
        text = insert_after_record(text, "POWER-REBOOT-BUZZ-MONITOR-LOSS", POWER_RECORDS)
        added.append("POWER-SMART-PLUG-OFFLINE")

    KB_PATH.write_text(text, encoding=ENC)
    print("Added:", ", ".join(added) if added else "nothing (all present)")


if __name__ == "__main__":
    main()
