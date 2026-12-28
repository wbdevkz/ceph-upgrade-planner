"""Plan one safe action from a simulated OpenStack storage inventory."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Host:
    name: str
    domain: str
    release: int
    online: bool = True
    drained: bool = False


def plan(hosts, pools, target, clean=True):
    """Each pool is a set of replica hosts. Require two available domains."""
    index = {h.name: h for h in hosts}
    if not hosts or len(hosts) != len(index) or not pools:
        raise ValueError("Missing or duplicate inventory")
    if any(not set(p) <= index.keys() or len(set(p)) < 3 for p in pools):
        raise ValueError("Incomplete replica placement")
    if any(h.release not in (target, target - 1) for h in hosts):
        raise ValueError("Only one release step is supported")
    if not clean or any(not h.online for h in hosts):
        return "wait", "health"
    drained = [h for h in hosts if h.drained]
    if len(drained) > 1:
        return "wait", "multiple maintenance windows"
    if drained and drained[0].release == target:
        return "restore", drained[0].name
    candidates = drained or sorted((h for h in hosts if h.release < target), key=lambda h: h.name)
    if not candidates:
        return "complete", ""
    for h in candidates:
        if all(len({index[n].domain for n in p if n != h.name}) >= 2 for p in pools):
            return ("upgrade" if h.drained else "drain"), h.name
    return "wait", "fault domains"


if __name__ == "__main__":
    cluster = [Host(n, n, 1) for n in "abc"]
    while True:
        action, name = plan(cluster, ["abc"], 2)
        print(action, name)
        if action in ("complete", "wait"):
            break
        changes = {"drain": {"drained": True}, "upgrade": {"release": 2},
                   "restore": {"drained": False}}[action]
        cluster = [replace(h, **changes) if h.name == name else h for h in cluster]
