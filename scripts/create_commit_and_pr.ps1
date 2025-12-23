#!/usr/bin/env pwsh
<#
Helper script to initialize a git repo (if needed), create a branch, commit changes and optionally push + open a PR using GitHub CLI.
Usage:
  pwsh scripts\create_commit_and_pr.ps1 -RemoteUrl "git@github.com:youruser/yourrepo.git" -CreatePR $true
#>
param(
    [string]$RemoteUrl = "",
    [switch]$CreatePR
)

function AbortIfNoGit {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Error "git is not installed or not on PATH. Install git and re-run."
        exit 1
    }
}

AbortIfNoGit

if (-not (Test-Path .git)) {
    git init
    Write-Output "Initialized new git repository."
}

$branch = "feat/agenda-cli"
Write-Output "Creating and switching to branch: $branch"
git checkout -b $branch

Write-Output "Staging changes..."
git add .

$commitMessage = @"
feat(agenda): add CLI to schedule events with Portuguese parsing and persistence

- Add `agenda add`, `agenda list` and `agenda remove` CLI subcommands
- Implement `parse_agenda_text` to parse Portuguese relative/explicit dates, times, reminders and weekly recurrence
- Store events as JSON (default: `data/agenda.json`) and add `load_event`/`save_event` helpers
- Add tests: `tests/test_agenda.py`, `tests/test_agenda_remove.py`
- Update docs: `SYSTEM_REQUIREMENTS.md`, add `requirements.txt`, update `CHANGELOG.md`

All tests pass locally (35 passed)
"@

Write-Output "Committing..."
# commit only if there are staged changes
$diffIndex = git diff --cached --name-only
if (-not $diffIndex) {
    Write-Output "No staged changes to commit."
} else {
    git commit -m $commitMessage
    Write-Output "Committed changes on branch $branch."
}

if ($RemoteUrl) {
    if (-not (git remote)) {
        git remote add origin $RemoteUrl
        Write-Output "Added remote origin: $RemoteUrl"
    }
    Write-Output "Pushing branch to origin..."
    git push -u origin $branch
    if ($CreatePR) {
        if (Get-Command gh -ErrorAction SilentlyContinue) {
            gh pr create --title "Add agenda CLI: schedule events in Portuguese (parsing & persistence)" --body-file "PR_DESCRIPTION.txt"
        } else {
            Write-Output "GitHub CLI 'gh' not found. Install GH CLI to create PR automatically, or open one manually."
        }
    }
} else {
    Write-Output "No remote URL provided. To push and open a PR, run: git remote add origin <URL> ; git push -u origin $branch ; gh pr create --title \"Add agenda CLI...\" --body-file PR_DESCRIPTION.txt"
}

Write-Output "Done."