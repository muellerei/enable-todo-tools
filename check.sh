#!/bin/sh
# Every check the CI runs, in the same order. Run it from the repository root: sh check.sh
set -eu

claude plugin validate . --strict
claude plugin test .

# Prints the event a session starts with, which lists its tools. `/exit` is handled without a model call, so this needs no
# sign-in and costs nothing. The variables are taken out because a shell inside Claude Code may carry them, this mod included.
# The start with the mod also lays down .claude-plugin/types/ for tsc, which Claude Code does only while it watches plugin folders.
session_start() {
  env -u CLAUDE_CODE_ENABLE_TODO_TOOLS -u CLAUDE_CODE_ENABLE_TASKS -u CLAUDE_CODE_PLUGIN_DIRS CLAUDE_CODE_PLUGIN_DIR_WATCH=1 \
    claude "$@" --setting-sources "" --strict-mcp-config --no-session-persistence --model sonnet \
    --output-format stream-json --verbose -p /exit < /dev/null | grep '"subtype":"init"' ||
    { echo "Claude Code printed no init event" >&2; return 1; }
}
# The tests answer env.set themselves, so only a real start shows that the variable still brings the tools back.
without=$(session_start)
with=$(session_start --plugin-dir .)
for tool in TaskCreate TaskGet TaskList TaskUpdate; do
  case $without in *"\"$tool\""*) echo "$tool is there without the mod: this Claude Code no longer leaves it out"; exit 1 ;; esac
  case $with in *"\"$tool\""*) ;; *) echo "$tool is missing with the mod"; exit 1 ;; esac
done
echo "todo tools: off without the mod, on with it"
npx -p typescript@5 tsc -p .

npx prettier@3 --check hooks docs
# Exact version: Biome adds rules to its recommended set in minor releases, which would turn the CI red with no change here.
npx @biomejs/biome@2.6.5 lint --error-on-warnings
python3 docs/src/check.py
python3 docs/src/banner.py && python3 docs/src/banner.py --social && git diff --exit-code -- docs
echo "all checks passed"
