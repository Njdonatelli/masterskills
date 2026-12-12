<#
.SYNOPSIS
    Bundles Antigravity session context and sends a prompt to Claude Code (OAuth).
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$ConversationId,

    [Parameter(Mandatory = $true)]
    [string]$Prompt,

    # Nick's rule (2026-12-11): Claude Code always starts from the home folder so it
    # loads the global setup; the Antigravity workspace is passed as context instead.
    [string]$Cwd = 'C:\Users\nicol',

    [string]$Workspace = (Get-Location).Path,

    [ValidateSet("headless", "interactive")]
    [string]$Mode = "headless",

    [ValidateSet("plan", "acceptEdits", "default")]
    [string]$PermissionMode = "plan",

    [ValidateSet("sonnet", "opus", "haiku")]
    [string]$Model = "sonnet",

    [int]$MaxTranscriptLines = 40,

    [string[]]$ExtraFiles = @()
)

$ErrorActionPreference = "Stop"

$claudeExe = "C:\Users\nicol\.local\bin\claude.exe"
if (-not (Test-Path $claudeExe)) {
    throw "Claude Code binary not found at $claudeExe"
}

$brainDir = Join-Path "C:\Users\nicol\.gemini\antigravity\brain" $ConversationId
$scratchDir = Join-Path $brainDir "scratch"
if (-not (Test-Path $scratchDir)) {
    New-Item -ItemType Directory -Path $scratchDir -Force | Out-Null
}

$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$bundlePath = Join-Path $scratchDir "claude_code_handoff_$timestamp.md"

$sb = [System.Text.StringBuilder]::new()
[void]$sb.AppendLine("# Antigravity -> Claude Code Context Handoff")
[void]$sb.AppendLine("")
[void]$sb.AppendLine("- **Timestamp:** $(Get-Date -Format 'o')")
[void]$sb.AppendLine("- **Conversation ID:** ``$ConversationId``")
[void]$sb.AppendLine("- **Antigravity workspace:** ``$Workspace``")
[void]$sb.AppendLine("- **Claude Code working directory:** ``$Cwd``")
[void]$sb.AppendLine("")

# 1. Artifacts in brain directory
if (Test-Path $brainDir) {
    $artifacts = Get-ChildItem -Path $brainDir -Filter "*.md" -File -ErrorAction SilentlyContinue
    if ($artifacts) {
        [void]$sb.AppendLine("## Artifacts")
        foreach ($art in $artifacts) {
            [void]$sb.AppendLine("- ``$($art.FullName)``")
        }
        [void]$sb.AppendLine("")
    }
}

# 2. Extra files
if ($ExtraFiles.Count -gt 0) {
    [void]$sb.AppendLine("## Referenced Files")
    foreach ($f in $ExtraFiles) {
        [void]$sb.AppendLine("- ``$f``")
    }
    [void]$sb.AppendLine("")
}

# 3. Recent transcript entries
$transcriptPath = Join-Path $brainDir ".system_generated\logs\transcript.jsonl"
if (Test-Path $transcriptPath) {
    [void]$sb.AppendLine("## Recent Antigravity Transcript (last $MaxTranscriptLines entries)")
    [void]$sb.AppendLine("Full transcript: ``$transcriptPath``")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine('```jsonl')
    $lines = Get-Content -Path $transcriptPath -Tail $MaxTranscriptLines -ErrorAction SilentlyContinue
    foreach ($line in $lines) {
        [void]$sb.AppendLine($line)
    }
    [void]$sb.AppendLine('```')
    [void]$sb.AppendLine("")
}

[void]$sb.AppendLine("## Task Prompt")
[void]$sb.AppendLine($Prompt)

Set-Content -Path $bundlePath -Value $sb.ToString() -Encoding UTF8

$fullPrompt = "Read the Antigravity context handoff file at '$bundlePath' first, then execute the Task Prompt inside it.`n`nTask Prompt:`n$Prompt"

# Ensure OAuth is used (never accidentally bill ANTHROPIC_API_KEY)
$prevApiKey = $env:ANTHROPIC_API_KEY
Remove-Item Env:\ANTHROPIC_API_KEY -ErrorAction SilentlyContinue

try {
    if ($Mode -eq "headless") {
        Push-Location $Cwd
        try {
            Write-Host "[claude-code-handoff] Bundle: $bundlePath" -ForegroundColor Cyan
            & $claudeExe -p $fullPrompt --model $Model --permission-mode $PermissionMode
            exit $LASTEXITCODE
        }
        finally {
            Pop-Location
        }
    }
    else {
        $escapedPrompt = $fullPrompt.Replace('"', '\"')
        $argList = @("-NoExit", "-Command", "Set-Location '$Cwd'; Remove-Item Env:\ANTHROPIC_API_KEY -ErrorAction SilentlyContinue; & '$claudeExe' --model $Model `"$escapedPrompt`"")
        Start-Process -FilePath "pwsh" -ArgumentList $argList
        Write-Host "[claude-code-handoff] Launched interactive Claude Code window. Bundle: $bundlePath" -ForegroundColor Green
    }
}
finally {
    if ($null -ne $prevApiKey) {
        $env:ANTHROPIC_API_KEY = $prevApiKey
    }
}
