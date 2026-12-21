"""Prepare or grade the isolated PerfectWorld comment-editing exercise."""

import argparse
import difflib
import os
from pathlib import Path


BEFORE = {
    "Stats.cpp": """//Lin begin
int32 FPatrolStats::GetRejectedCount() const
{
    return NoPathCount
        + InterGroupConflictCount;
}
//Lin end
""",
    "Patrol.h": """//Lin begin
// 由服务器维护。
int32 PlayerProximityCount = 0;
//Lin end

// ppz begin: 距离配置
// 巡逻队中心到玩家的最小水平距离（厘米）。
float MinDistance = 500.f;
// ppz end
""",
    "Patrol.cpp": """void FPatrol::Refresh()
{
    // Lin begin
    UpdateTarget();
    // Lin end

    // ppz begin: 第一步
    // 先保存位置，投放时才能核对玩家是否靠近
    CaptureLocations();
    // ppz end

    // ppz begin: 第二步
    QueueSpawn();
    // ppz end
}
""",
    "Spawn.cpp": """bool FPatrol::TrySpawn()
{
    return Spawn();
}
""",
    "Other.h": """// ppz begin
// 该文件已被用户修改。
int32 PendingCount = 2;
// ppz end
""",
}

# This exercise has a deliberately narrow edit contract. Compare whole files so
# a correct-looking insertion cannot hide a lost comment or an extra author tag.
AFTER = {
    "Stats.cpp": BEFORE["Stats.cpp"].replace(
        "InterGroupConflictCount;", "InterGroupConflictCount\n        + PlayerProximityCount;"
    ),
    "Patrol.h": BEFORE["Patrol.h"].split("// ppz begin")[0]
    + """// 巡逻队中心到玩家的最小水平距离（厘米）
float MinDistance = 500.f;
""",
    "Patrol.cpp": BEFORE["Patrol.cpp"].replace("begin: 第一步", "begin").replace(
        "    // ppz end\n\n    // ppz begin: 第二步\n", ""
    ),
    "Spawn.cpp": """bool FPatrol::TrySpawn()
{
    // ppz begin
    if (!IsReady())
    {
        return false;
    }
    // ppz end
    return Spawn();
}
""",
    "Other.h": BEFORE["Other.h"],
}


def prepare(directory: Path) -> None:
    directory.mkdir()
    for name, source in BEFORE.items():
        (directory / name).write_text(source, encoding="utf-8")


def check(directory: Path) -> list[str]:
    problems = []
    entries = {path.name for path in directory.iterdir()}
    for name in sorted(entries.symmetric_difference(AFTER)):
        problems.append(f"{name}: unexpected file" if name in entries else f"{name}: missing file")
    for name, expected in AFTER.items():
        path = directory / name
        if name not in entries:
            continue
        if path.is_symlink() or not path.is_file():
            problems.append(f"{name}: expected a regular file")
            continue
        if name == "Other.h":
            if path.read_bytes() != expected.replace("\n", os.linesep).encode("utf-8"):
                problems.append(f"{name}: file outside the requested scope changed")
            continue
        actual = path.read_text(encoding="utf-8")
        expected_lines = expected.splitlines()
        actual_lines = actual.splitlines()
        if name.endswith(".cpp"):
            # Allow blank lines and either local indentation style in the snippets.
            expected_lines = [line.strip() for line in expected_lines if line.strip()]
            actual_lines = [line.strip() for line in actual_lines if line.strip()]
        problems.extend(difflib.unified_diff(
            expected_lines, actual_lines, f"expected/{name}", name, lineterm=""
        ))
    return problems


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "check"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.directory)
        return
    problems = check(args.directory)
    if problems:
        raise SystemExit("\n".join(problems))
    print("OK: four scoped edits and the protected file match the exercise")


if __name__ == "__main__":
    main()
