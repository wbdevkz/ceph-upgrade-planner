# Which host can drain?

Java 17–21 · [Decision logic](Maintenance.java) · [Executable checks](Demo.java)

Evaluate A and B independently. Two healthy zones must remain. A is east, B is west. Move C to compare layouts.

From this directory run `sh run.sh` with JDK 17 or 21. The program checks **C in west** and **C in north** and prints both traces. A failed invariant exits with a nonzero status.

This standalone port isolates the core decision using in-memory state. The original interface and storage remain in the parent project. The [Spring Boot lab](https://wbdevkz.github.io/java-backend-lab/#Maintenance) presents the same cases. Synthetic examples developed with Codex.
