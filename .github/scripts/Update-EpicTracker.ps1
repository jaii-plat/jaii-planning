<#
.SYNOPSIS
    Writes live issue statistics into each epic: done, in progress, in review, blocked (and by what), to do, won't do.

.DESCRIPTION
    An epic is an open issue with the label "epic" or the issue type "Epic" (or the one you pass with -Epic).
    Its issues are ALL of its GitHub sub-issues, at every level (epic -> feature -> story -> task ...),
    unless you pass -DirectOnly. Each row shows its parent so the tree can still be read.
    The status of each issue comes from:
      - closed as completed                                  -> Done
      - closed as not planned / duplicate                    -> Won't do
      - open with label "status: blocked", or blocked by an
        open issue (GitHub "blocked by" link)                -> Blocked
      - open with label "status: in review"                  -> In review
      - open with label "status: in progress"                -> In progress
      - any other open issue                                 -> To do
    A blocked issue explains itself with its open "blocked by" issues and/or a line in its body:
        **Blocked:** waiting for the lead to approve the config flags
    The script replaces only the block between <!-- tracker:start --> and <!-- tracker:end --> in the epic body
    (it adds the block at the end the first time). Everything else in the epic body is left as it is.

    Needs the GitHub CLI (gh) signed in with write access to issues. Runs on Windows PowerShell 5.1 and PowerShell 7.

    Works in any repository: -Repo defaults to the repository of the current folder (gh repo view).

.EXAMPLE
    .\Update-EpicTracker.ps1 -DryRun                          # print the block for every open epic, change nothing
.EXAMPLE
    .\Update-EpicTracker.ps1 -Epic 1                          # update epic #1 in the current folder's repo
.EXAMPLE
    .\Update-EpicTracker.ps1 -Repo owner/name -Epic 494 -DryRun
#>
[CmdletBinding()]
param(
    [string]$Repo = '',
    [int]$Epic = 0,
    [int]$RecentDays = 14,
    [switch]$DirectOnly,
    [string]$ScriptHint = '',
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8

$StartMarker = '<!-- tracker:start -->'
$EndMarker = '<!-- tracker:end -->'
$LabelInProgress = 'status: in progress'
$LabelInReview = 'status: in review'
$LabelBlocked = 'status: blocked'
$Now = [DateTime]::UtcNow

$Gh = (Get-Command gh -ErrorAction SilentlyContinue).Source
if (-not $Gh) { $Gh = Join-Path $env:ProgramFiles 'GitHub CLI\gh.exe' }
if (-not (Test-Path $Gh)) { throw 'GitHub CLI (gh) not found. Install it and run "gh auth login".' }

if (-not $Repo) {
    $Repo = (& $Gh repo view --json nameWithOwner --jq .nameWithOwner 2>$null | Out-String).Trim()
    if (-not $Repo) { throw 'No -Repo given and the current folder is not a GitHub repository. Pass -Repo owner/name.' }
}
if (-not $ScriptHint) { $ScriptHint = '.github/scripts/Update-EpicTracker.ps1' }

function Get-Emoji([int]$code) { [char]::ConvertFromUtf32($code) }
$Icon = @{
    'Done'        = Get-Emoji 0x2705
    'In progress' = Get-Emoji 0x1F6A7
    'In review'   = Get-Emoji 0x1F440
    'Blocked'     = Get-Emoji 0x26D4
    'To do'       = Get-Emoji 0x1F4CB
    "Won't do"    = Get-Emoji 0x1F6AB
}
$StatusOrder = @('Done', 'In progress', 'In review', 'Blocked', 'To do', "Won't do")

function Invoke-GhApi {
    param([string]$Path, [string]$Method = 'GET', [string]$InputFile)
    $ghArgs = @('api', '-H', 'Accept: application/vnd.github+json', '-X', $Method, $Path)
    if ($InputFile) { $ghArgs += @('--input', $InputFile) }
    $out = & $Gh @ghArgs
    if ($LASTEXITCODE -ne 0) { throw "gh api $Method $Path failed (exit $LASTEXITCODE)." }
    $text = ($out -join "`n").Trim()
    if (-not $text) { return @() }
    $parsed = ConvertFrom-Json $text
    return $parsed
}

function Get-Days([string]$Iso) {
    if (-not $Iso) { return $null }
    return [int][Math]::Floor(($Now - [DateTime]::Parse($Iso).ToUniversalTime()).TotalDays)
}

function Format-Date([string]$Iso) {
    if (-not $Iso) { return '' }
    return [DateTime]::Parse($Iso).ToUniversalTime().ToString('yyyy-MM-dd')
}

function Format-Title([string]$Title) { return $Title.Replace('|', '\|') }

function Format-Share([int]$Count, [int]$Total) {
    if ($Total -eq 0) { return '0%' }
    return ('{0}%' -f [int][Math]::Round(100.0 * $Count / $Total))
}

function Get-Bar([int]$Done, [int]$Total) {
    $width = 20
    $filled = 0
    if ($Total -gt 0) { $filled = [int][Math]::Round($width * $Done / $Total) }
    return ([string][char]0x2588 * $filled) + ([string][char]0x2591 * ($width - $filled))
}

function Get-StatusSince($Number, [string]$Label) {
    $events = @(Invoke-GhApi "repos/$Repo/issues/$Number/events?per_page=100")
    $hit = $events | Where-Object { $_.event -eq 'labeled' -and $_.label.name -eq $Label } | Select-Object -Last 1
    if ($hit) { return $hit.created_at }
    return $null
}

function Get-Descendants([int]$Number, [int]$Depth) {
    # Returns @{ Issue; Parent; Depth } for every sub-issue under $Number (recursive unless -DirectOnly).
    $found = New-Object System.Collections.Generic.List[object]
    $children = @(Invoke-GhApi "repos/$Repo/issues/$Number/sub_issues?per_page=100")
    foreach ($child in $children) {
        $found.Add([pscustomobject]@{ Issue = $child; Parent = $Number; Depth = $Depth })
        $hasChildren = $true
        if ($child.sub_issues_summary) { $hasChildren = ([int]$child.sub_issues_summary.total -gt 0) }
        if (-not $DirectOnly -and $hasChildren -and $Depth -lt 10) {
            foreach ($d in (Get-Descendants ([int]$child.number) ($Depth + 1))) { $found.Add($d) }
        }
    }
    return $found
}

function ConvertTo-TrackerItem($Node) {
    $Issue = $Node.Issue
    $labels = @($Issue.labels | ForEach-Object { $_.name })
    $type = 'Issue'
    if ($Issue.type -and $Issue.type.name) { $type = $Issue.type.name }
    $assignees = @($Issue.assignees | ForEach-Object { '@' + $_.login })
    $item = [ordered]@{
        Number    = [int]$Issue.number
        Title     = [string]$Issue.title
        Parent    = [int]$Node.Parent
        Depth     = [int]$Node.Depth
        Type      = $type
        Labels    = $labels
        Assignees = $assignees
        Created   = [string]$Issue.created_at
        Closed    = [string]$Issue.closed_at
        Status    = ''
        Since     = $null
        BlockedBy = @()
        Reason    = ''
    }

    if ($Issue.state -eq 'closed') {
        if ($Issue.state_reason -eq 'completed') { $item.Status = 'Done' } else { $item.Status = "Won't do" }
        $item.Since = $item.Closed
        return [pscustomobject]$item
    }

    $openBlockers = @()
    $openBlockers = @(Invoke-GhApi "repos/$Repo/issues/$($Issue.number)/dependencies/blocked_by?per_page=100" |
        Where-Object { $_.state -eq 'open' } | ForEach-Object { '#' + $_.number })
    $item.BlockedBy = $openBlockers
    $match = [regex]::Match([string]$Issue.body, '(?im)^\s*\**\s*Blocked:\s*\**\s*(.+?)\s*$')
    if ($match.Success) { $item.Reason = $match.Groups[1].Value }

    if ($labels -contains $LabelBlocked -or $openBlockers.Count -gt 0) {
        $item.Status = 'Blocked'
        $item.Since = Get-StatusSince $Issue.number $LabelBlocked
    }
    elseif ($labels -contains $LabelInReview) {
        $item.Status = 'In review'
        $item.Since = Get-StatusSince $Issue.number $LabelInReview
    }
    elseif ($labels -contains $LabelInProgress) {
        $item.Status = 'In progress'
        $item.Since = Get-StatusSince $Issue.number $LabelInProgress
    }
    else {
        $item.Status = 'To do'
        $item.Since = $item.Created
    }
    if (-not $item.Since) { $item.Since = $item.Created }
    return [pscustomobject]$item
}

function Format-Who($Item) {
    if ($Item.Assignees.Count -eq 0) { return '_unassigned_' }
    return ($Item.Assignees -join ', ')
}

function New-TrackerBlock($EpicNumber) {
    $nodes = @(Get-Descendants $EpicNumber 1)
    $items = @($nodes | ForEach-Object { ConvertTo-TrackerItem $_ } | Sort-Object Number)
    $total = $items.Count
    $count = @{}
    foreach ($s in $StatusOrder) { $count[$s] = @($items | Where-Object { $_.Status -eq $s }).Count }
    $planned = $total - $count["Won't do"]

    $md = New-Object System.Collections.Generic.List[string]
    $md.Add($StartMarker)
    $md.Add('## Tracker')
    $md.Add('')
    $md.Add(('_Updated {0} UTC by `{1}`. Do not edit between the tracker markers; change the issues instead._' -f $Now.ToString('yyyy-MM-dd HH:mm'), $ScriptHint))
    $md.Add('')
    $md.Add(('**Progress:** `{0}` **{1} of {2} done ({3})**' -f (Get-Bar $count['Done'] $planned), $count['Done'], $planned, (Format-Share $count['Done'] $planned)))
    $md.Add('')
    $md.Add('| Status | Issues | Share |')
    $md.Add('|---|---:|---:|')
    foreach ($s in $StatusOrder) { $md.Add(('| {0} {1} | {2} | {3} |' -f $Icon[$s], $s, $count[$s], (Format-Share $count[$s] $total))) }
    $md.Add(('| **Total** | **{0}** | 100% |' -f $total))
    $md.Add('')

    $md.Add('### By type')
    $md.Add('')
    $md.Add('| Type | Total | Done | In progress | In review | Blocked | To do | Won''t do |')
    $md.Add('|---|---:|---:|---:|---:|---:|---:|---:|')
    foreach ($group in ($items | Group-Object Type | Sort-Object Name)) {
        $row = '| {0} | {1}' -f $group.Name, $group.Count
        foreach ($s in $StatusOrder) { $row += ' | ' + @($group.Group | Where-Object { $_.Status -eq $s }).Count }
        $md.Add($row + ' |')
    }
    $md.Add('')

    $md.Add('### By label')
    $md.Add('')
    $md.Add('| Label | Total | Open | Done |')
    $md.Add('|---|---:|---:|---:|')
    $skip = @('epic', $LabelInProgress, $LabelInReview, $LabelBlocked)
    $allLabels = @($items | ForEach-Object { $_.Labels } | Where-Object { $skip -notcontains $_ } | Sort-Object -Unique)
    foreach ($label in $allLabels) {
        $withLabel = @($items | Where-Object { $_.Labels -contains $label })
        $open = @($withLabel | Where-Object { $_.Status -ne 'Done' -and $_.Status -ne "Won't do" }).Count
        $done = @($withLabel | Where-Object { $_.Status -eq 'Done' }).Count
        $md.Add(('| `{0}` | {1} | {2} | {3} |' -f $label, $withLabel.Count, $open, $done))
    }
    $md.Add('')

    $blocked = @($items | Where-Object { $_.Status -eq 'Blocked' })
    $md.Add(('### {0} Blocked ({1})' -f $Icon['Blocked'], $blocked.Count))
    $md.Add('')
    if ($blocked.Count -eq 0) { $md.Add('Nothing is blocked.') }
    else {
        $md.Add('| Issue | Blocked by | Reason | Waiting (days) | Owner |')
        $md.Add('|---|---|---|---:|---|')
        foreach ($i in $blocked) {
            $by = '-'
            if ($i.BlockedBy.Count -gt 0) { $by = $i.BlockedBy -join ', ' }
            $reason = $i.Reason
            if (-not $reason) {
                if ($i.BlockedBy.Count -gt 0) { $reason = 'waiting for the blocking issue' } else { $reason = '**no reason given**' }
            }
            $md.Add(('| #{0} {1} | {2} | {3} | {4} | {5} |' -f $i.Number, (Format-Title $i.Title), $by, $reason.Replace('|', '\|'), (Get-Days $i.Since), (Format-Who $i)))
        }
    }
    $md.Add('')

    foreach ($s in @('In progress', 'In review')) {
        $list = @($items | Where-Object { $_.Status -eq $s })
        $md.Add(('### {0} {1} ({2})' -f $Icon[$s], $s, $list.Count))
        $md.Add('')
        if ($list.Count -eq 0) { $md.Add('None.') }
        else {
            $md.Add(('| Issue | Type | Owner | {0} since | Days |' -f $s))
            $md.Add('|---|---|---|---|---:|')
            foreach ($i in $list) {
                $md.Add(('| #{0} {1} | {2} | {3} | {4} | {5} |' -f $i.Number, (Format-Title $i.Title), $i.Type, (Format-Who $i), (Format-Date $i.Since), (Get-Days $i.Since)))
            }
        }
        $md.Add('')
    }

    $todo = @($items | Where-Object { $_.Status -eq 'To do' })
    $md.Add(('### {0} To do ({1})' -f $Icon['To do'], $todo.Count))
    $md.Add('')
    if ($todo.Count -eq 0) { $md.Add('None.') }
    else {
        $md.Add('| Issue | Type | Owner | Age (days) | Blocks |')
        $md.Add('|---|---|---|---:|---|')
        foreach ($i in $todo) {
            $blocks = @($items | Where-Object { $_.BlockedBy -contains ('#' + $i.Number) } | ForEach-Object { '#' + $_.Number })
            $blocksText = '-'
            if ($blocks.Count -gt 0) { $blocksText = $blocks -join ', ' }
            $md.Add(('| #{0} {1} | {2} | {3} | {4} | {5} |' -f $i.Number, (Format-Title $i.Title), $i.Type, (Format-Who $i), (Get-Days $i.Created), $blocksText))
        }
    }
    $md.Add('')

    $recent = @($items | Where-Object { $_.Status -eq 'Done' -and (Get-Days $_.Closed) -le $RecentDays } | Sort-Object Closed -Descending)
    $md.Add(('### {0} Done in the last {1} days ({2})' -f $Icon['Done'], $RecentDays, $recent.Count))
    $md.Add('')
    if ($recent.Count -eq 0) { $md.Add('None.') }
    else {
        $md.Add('| Issue | Type | Closed | Open for (days) |')
        $md.Add('|---|---|---|---:|')
        foreach ($i in $recent) {
            $lead = [int][Math]::Floor(([DateTime]::Parse($i.Closed) - [DateTime]::Parse($i.Created)).TotalDays)
            $md.Add(('| #{0} {1} | {2} | {3} | {4} |' -f $i.Number, (Format-Title $i.Title), $i.Type, (Format-Date $i.Closed), $lead))
        }
    }
    $md.Add('')

    $open = @($items | Where-Object { $_.Status -ne 'Done' -and $_.Status -ne "Won't do" })
    $done = @($items | Where-Object { $_.Status -eq 'Done' })
    $md.Add('### Flow')
    $md.Add('')
    $md.Add(('- Closed in the last 7 days: **{0}**; last 30 days: **{1}**' -f @($done | Where-Object { (Get-Days $_.Closed) -le 7 }).Count, @($done | Where-Object { (Get-Days $_.Closed) -le 30 }).Count))
    if ($done.Count -gt 0) {
        $avg = ($done | ForEach-Object { ([DateTime]::Parse($_.Closed) - [DateTime]::Parse($_.Created)).TotalDays } | Measure-Object -Average).Average
        $md.Add(('- Average time from opened to closed: **{0:0.#} days** (issues for work done before tracking started count as 0)' -f $avg))
    }
    if ($open.Count -gt 0) {
        $oldest = $open | Sort-Object Created | Select-Object -First 1
        $md.Add(('- Oldest open issue: #{0} ({1} days)' -f $oldest.Number, (Get-Days $oldest.Created)))
    }
    $md.Add(('- Open issues without an owner: **{0}** of {1}' -f @($open | Where-Object { $_.Assignees.Count -eq 0 }).Count, $open.Count))
    $md.Add(('- Open bugs: **{0}**; open security issues: **{1}**' -f @($open | Where-Object { $_.Type -eq 'Bug' }).Count, @($open | Where-Object { $_.Labels -contains 'security' }).Count))
    $md.Add(('- Blocked by another issue: **{0}**; blocked by a decision or outside wait: **{1}**' -f @($blocked | Where-Object { $_.BlockedBy.Count -gt 0 }).Count, @($blocked | Where-Object { $_.BlockedBy.Count -eq 0 }).Count))
    $md.Add('')

    $md.Add('<details><summary>All issues</summary>')
    $md.Add('')
    $md.Add('| Issue | Parent | Type | Status | Owner |')
    $md.Add('|---|---|---|---|---|')
    foreach ($i in $items) { $md.Add(('| #{0} {1} | #{2} | {3} | {4} {5} | {6} |' -f $i.Number, (Format-Title $i.Title), $i.Parent, $i.Type, $Icon[$i.Status], $i.Status, (Format-Who $i))) }
    $md.Add('')
    $md.Add('</details>')
    $md.Add($EndMarker)
    return ($md -join "`n")
}

$epics = @()
if ($Epic -gt 0) { $epics = @($Epic) }
else {
    $byLabel = @(Invoke-GhApi "repos/$Repo/issues?labels=epic&state=open&per_page=100" | ForEach-Object { [int]$_.number })
    $byType = @(Invoke-GhApi "repos/$Repo/issues?type=Epic&state=open&per_page=100" | Where-Object { -not $_.pull_request } | ForEach-Object { [int]$_.number })
    $epics = @($byLabel + $byType | Sort-Object -Unique)
}
if ($epics.Count -eq 0) { Write-Warning 'No open issue with the label "epic" or the type "Epic". Pass -Epic <number>.'; return }

foreach ($number in $epics) {
    $block = New-TrackerBlock $number
    if ($DryRun) {
        Write-Output "----- epic #$number (dry run, nothing changed) -----"
        Write-Output $block
        continue
    }
    $issue = Invoke-GhApi "repos/$Repo/issues/$number"
    $body = ([string]$issue.body).Replace("`r`n", "`n")
    $start = $body.IndexOf($StartMarker)
    $end = $body.IndexOf($EndMarker)
    if ($start -ge 0 -and $end -gt $start) {
        $newBody = $body.Substring(0, $start) + $block + $body.Substring($end + $EndMarker.Length)
    }
    else {
        $newBody = $body.TrimEnd() + "`n`n" + $block + "`n"
    }
    if ($newBody -eq $body) { Write-Output "epic #${number}: no change"; continue }
    $file = [IO.Path]::GetTempFileName()
    try {
        $json = @{ body = $newBody } | ConvertTo-Json -Compress
        [IO.File]::WriteAllText($file, $json, (New-Object Text.UTF8Encoding $false))
        $null = Invoke-GhApi "repos/$Repo/issues/$number" -Method PATCH -InputFile $file
        Write-Output "epic #${number}: tracker updated"
    }
    finally { Remove-Item $file -ErrorAction SilentlyContinue }
}
