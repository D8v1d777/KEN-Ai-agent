"""
Insert additional sourced KB records into knowledge/kb.py.

Appends new consumer-relevant records to the networking, phone, and power
domain lists. Every record cites existing source IDs from
TRAINING_SOURCES.md (no new source IDs required). Run from the ken/ dir.
"""

from pathlib import Path

KB_PATH = Path("knowledge/kb.py")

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
    # Insert right after the closing line of the anchor record.
    insert_at = close_idx + 1
    new_lines = lines[:insert_at] + [new_records.rstrip("\n")] + lines[insert_at:]
    return "\n".join(new_lines)


def main() -> None:
    text = KB_PATH.read_text()

    # networking: anchor on its last record
    text = insert_after_record(text, "NET-LAPTOP-NAS-VPN-IPV6", NET_RECORDS)
    # phone: anchor on its last record
    text = insert_after_record(text, "PHONE-CHARGES-WHEN-WIGGLING", PHONE_RECORDS)
    # power: anchor on its last record
    text = insert_after_record(text, "POWER-TV-STANDBY-POWER", POWER_RECORDS)

    KB_PATH.write_text(text)
    print("Inserted NET-ISP-OUTAGE, NET-WIFI-SLOW-SPEED, PHONE-APP-CRASH-LOOP,")
    print("PHONE-SCREEN-FREEZING, POWER-SMART-PLUG-OFFLINE into knowledge/kb.py")


if __name__ == "__main__":
    main()
