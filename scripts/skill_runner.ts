import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
