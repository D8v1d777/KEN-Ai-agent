"""
Ken - Tool Set: Safe Local Probes (CLI entry point over T3)
==============================================================
Thin command-line entry point for Ken's allowlisted safe probes.
Every probe execution goes through T3LocalExecution, which enforces
the safe allowlist and the C-10 destructive-action guardrail.

Usage:
    python -m tools.probes ping 127.0.0.1
    python -m tools.probes storage_usage
    python -m tools.probes adapter_status
"""

import json
import sys
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from skills.t3_execution import T3LocalExecution
from storage.memory import KenMemory


def main(argv: Optional[List[str]] = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("Ken safe-probe tool. Usage: python -m tools.probes <probe> [target]")
        print("Probes: ping, port_scan, wifi_status, adapter_status, log_tail,")
        print("        battery_charger_state, storage_usage, led_blink_code")
        return 2

    probe_type = argv[0]
    target = argv[1] if len(argv) > 1 else None

    memory = KenMemory()
    t3 = T3LocalExecution(memory)

    result = t3.execute_probe(probe_type, target=target, case_id="cli_tool")

    out = {
        "probe": result.probe_type,
        "success": result.success,
        "safe": result.safe,
        "output": result.output,
        "error": result.error,
        "source_ids": result.source_ids,
    }
    print(json.dumps(out, indent=2))

    # Counters are persisted by T3 via KenMemory; save for audit
    memory.save()
    return 0 if result.success else 1


if __name__ == "__main__":
    raise SystemExit(main())
