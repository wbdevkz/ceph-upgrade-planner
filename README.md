# Ceph upgrade planner · Python

[Java 17–21 implementation](java/) · [Compare two recorded runs](https://wbdevkz.github.io/java-backend-lab/#Maintenance)

A model of one operational decision in an OpenStack storage deployment. Which replica host can enter maintenance without losing two-domain availability? Built with Codex.

```sh
python3 planner.py
python3 -m unittest -v
```

The example advances three hosts from release 1 to 2. Each iteration computes a single action from observed state. For each host expect drain → upgrade → restore, followed by complete. Restarting during maintenance resumes the drained host. If health is degraded, the planner waits.

[Tests](test_planner.py) exercise lost hosts, shared racks, incomplete placement and restart recovery. Replica sets and domain names are synthetic. Each set must retain two distinct online domains after the proposed removal.

This is a teaching model, not an upgrade procedure. It issues no infrastructure commands. Real operators also need live cluster health, release compatibility, placement rules, capacity checks and coordination with other maintenance.
