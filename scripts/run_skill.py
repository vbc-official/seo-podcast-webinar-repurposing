#!/usr/bin/env python3
"""Python runner and input validator for seo-podcast-webinar-repurposing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "323",
  "slug": "seo-podcast-webinar-repurposing",
  "title": "Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets",
  "description": "Extracts maximum distribution ROI from a single webinar, podcast episode, or customer panel by systematically converting the transcript into 15 tailored SEO, social, email, and video assets.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Source Recording & Transcript",
      "detail": "Full transcript (with speaker labels and timestamps) plus video/audio link of the webinar or podcast."
    },
    {
      "field": "Guest / Speaker Details",
      "detail": "Speaker names, titles, handles, and approved takeaways or sensitive topics to omit."
    },
    {
      "field": "Target Channels",
      "detail": "Active channels across SEO blog, newsletter, LinkedIn, X, and vertical short-form video."
    },
    {
      "field": "Primary Conversion Offer",
      "detail": "On-demand replay page, template download, or product CTA to link where appropriate."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Transcript and Extract 5 Core Gems",
      "actions": [
        "Read the timestamped transcript to tag 5 distinct insights: 1 overarching framework, 2 contrarian takes, 1 tactical how-to, and 1 story/metric.",
        "Mark exact `[MM:SS - MM:SS]` clip boundaries for video editing."
      ]
    },
    {
      "stepTitle": "Produce the Long-Form Written Assets (Assets 1-3)",
      "actions": [
        "Asset 1: SEO-structured recap guide (not a raw transcript dump) targeting a clear keyword with H2/H3 takeaways.",
        "Asset 2: Newsletter deep-dive issue summarizing the sharpest insight + replay link; Asset 3: Sales/CS 1-page key-takeaways brief."
      ]
    },
    {
      "stepTitle": "Script Short-Form Video Clips (Assets 4-7)",
      "actions": [
        "Select 4 self-contained 30-60s video moments, writing a custom 3-second on-screen hook and caption for each.",
        "Verify each clip starts cleanly without 'As I was saying earlier...'."
      ]
    },
    {
      "stepTitle": "Draft Platform-Native Social Posts (Assets 8-14)",
      "actions": [
        "Write 3 LinkedIn text posts, 1 LinkedIn carousel outline (6-8 slides), 2 X standalone posts, and 1 X thread.",
        "Ensure each post focuses on ONE micro-argument rather than summarizing the whole hour."
      ]
    },
    {
      "stepTitle": "Build Visual Quote Cards & Distribution Schedule (Asset 15)",
      "actions": [
        "Pull 2-3 verbatim high-signal quotes for clean graphic cards or audiograms and tag speakers for amplification.",
        "Map all 15 assets onto a 3-week staggered publishing calendar."
      ]
    }
  ],
  "rules": [
    "1-to-15 Asset Mix: 1 SEO Guide + 1 Newsletter + 1 Internal Brief + 4 Video Clips + 3 LinkedIn Posts + 1 Carousel + 3 X Posts/Thread + 1 Quote-Card Set.",
    "Self-Contained Clip Rule: Every 30-60s video clip must deliver a complete setup and payoff without requiring the viewer to watch the full webinar.",
    "Speaker Tagging Rule: Verify all attributed quotes against the exact timestamped transcript."
  ],
  "pitfalls": [
    "Publishing a raw 8,000-word unedited transcript as a blog post and expecting it to rank.",
    "Posting all 15 assets on the same day instead of spacing them over 2-3 weeks.",
    "Cutting video clips that start mid-sentence with zero context."
  ],
  "checklist": [
    "Timestamped Transcript Highlight Map identifying the 5 core insights and 4 video clip ranges.",
    "Complete copy for all 15 multi-channel assets (SEO article outline/draft, newsletter, 4 clip hooks, 7 social posts, quote cards).",
    "3-week staggered distribution calendar with speaker-tagging notes.",
    "Quote-accuracy and link-tracking verification check."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
