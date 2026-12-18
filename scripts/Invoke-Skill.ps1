<#
.SYNOPSIS
PowerShell runner for standalone skill repository dat-bi-dashboard-storytelling.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dat-bi-dashboard-storytelling'
)

$ErrorActionPreference = 'Stop'
$SkillId = '208'
$SkillSlug = 'dat-bi-dashboard-storytelling'
$RepoUrl = 'https://github.com/vbc-official/dat-bi-dashboard-storytelling.git'

$RequiredInputs = @(
    @{ Field = 'Target Audience & Cadence'; Detail = 'Who uses the dashboard (CEO, VP Sales, Ops Lead) and how often (daily, weekly, monthly).' },
    @{ Field = 'Core Decisions Supported'; Detail = 'Top 3-5 questions or actions the user must take after viewing.' },
    @{ Field = 'KPIs and Dimensions'; Detail = 'Approved metrics, targets/budgets, and primary filter dimensions.' },
    @{ Field = 'BI Platform Constraints'; Detail = 'Target tool (Power BI, Tableau, Looker, Metabase) and screen size.' }
)
$Checklist = @(
    'Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table).',
    'Metric-to-chart mapping table with exact comparison baselines (WoW, YoY, vs Plan).',
    'Filter specification and default state definitions.',
    'Visual clarity & accessibility audit checklist (color, formatting, freshness timestamp).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing Executive BI Dashboards That Drive Decisions'
            Category = 'Data Analytics & Spreadsheets'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
