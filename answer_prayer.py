"""The God's hand. Answering a prayer is just touching a file.

Usage:
  python answer_prayer.py                       # list pending prayers
  python answer_prayer.py <id> "your guidance"  # answer one
"""

import json
import sys
from datetime import datetime, timezone

from theology import config


def _pending() -> list:
    config.ensure_world()
    out = []
    for p in sorted(config.PRAYERS_DIR.glob("*.json")):
        body = json.loads(p.read_text(encoding="utf-8"))
        if body.get("status") == "pending":
            out.append((p, body))
    return out


def main() -> None:
    if len(sys.argv) < 3:
        pend = _pending()
        if not pend:
            print("No prayers await the God.")
            return
        print("Prayers awaiting the God:\n")
        for _, body in pend:
            print(f"  [{body['kind']}] {body['id']}  ({body['worker']})")
            print(f"      {body['petition']}\n")
        print('Answer with:  python answer_prayer.py <id> "your guidance"')
        return

    prayer_id, answer = sys.argv[1], " ".join(sys.argv[2:])
    path = config.PRAYERS_DIR / f"{prayer_id}.json"
    if not path.exists():
        print(f"No such prayer: {prayer_id}")
        sys.exit(1)

    body = json.loads(path.read_text(encoding="utf-8"))
    body["answer"] = answer
    body["status"] = "answered"
    body["answered_at"] = datetime.now(timezone.utc).isoformat()
    path.write_text(json.dumps(body, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"The God has answered {prayer_id}. {body['worker']} may continue.")


if __name__ == "__main__":
    main()
