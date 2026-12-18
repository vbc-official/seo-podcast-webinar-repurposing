<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-podcast-webinar-repurposing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-podcast-webinar-repurposing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '323'
$SkillSlug = 'seo-podcast-webinar-repurposing'
$RepoUrl = 'https://github.com/vbc-official/seo-podcast-webinar-repurposing.git'

$RequiredInputs = @(
    @{ Field = 'Source Recording & Transcript'; Detail = 'Full transcript (with speaker labels and timestamps) plus video/audio link of the webinar or podcast.' },
    @{ Field = 'Guest / Speaker Details'; Detail = 'Speaker names, titles, handles, and approved takeaways or sensitive topics to omit.' },
    @{ Field = 'Target Channels'; Detail = 'Active channels across SEO blog, newsletter, LinkedIn, X, and vertical short-form video.' },
    @{ Field = 'Primary Conversion Offer'; Detail = 'On-demand replay page, template download, or product CTA to link where appropriate.' }
)
$Checklist = @(
    'Timestamped Transcript Highlight Map identifying the 5 core insights and 4 video clip ranges.',
    'Complete copy for all 15 multi-channel assets (SEO article outline/draft, newsletter, 4 clip hooks, 7 social posts, quote cards).',
    '3-week staggered distribution calendar with speaker-tagging notes.',
    'Quote-accuracy and link-tracking verification check.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets'
            Category = 'SEO, Content & Copywriting'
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
