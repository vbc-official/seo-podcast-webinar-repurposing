# Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets (Tái chế 1 Webinar hoặc Podcast dài thành 15 nội dung đa kênh)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-podcast-webinar-repurposing` | **License:** MIT

- **EN:** Extracts maximum distribution ROI from a single webinar, podcast episode, or customer panel by systematically converting the transcript into 15 tailored SEO, social, email, and video assets.
- **VI:** **Tái chế 1 Webinar hoặc Podcast dài thành 15 nội dung đa kênh** - Tối đa hóa hiệu quả phân phối từ một buổi webinar, tập podcast hoặc tọa đàm khách hàng bằng cách chuyển thể bản ghi thành 15 tài sản SEO, mạng xã hội, email và video chuyên biệt.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets** (**Tái chế 1 Webinar hoặc Podcast dài thành 15 nội dung đa kênh**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Maximizing reach after hosting a live webinar, virtual summit, or podcast interview.
- Keeping blog, newsletter, LinkedIn, X, and short-form video channels fed from one SME recording session per month.
- Turning unstructured 45-minute transcripts into distinct, channel-native pieces instead of lazy copy-paste.
- Building an editorial assembly line for lean marketing teams.

**Sample Prompts (EN / VI):**
- *"Use `seo-podcast-webinar-repurposing` to execute Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets for my current project."*
- *"Áp dụng skill `seo-podcast-webinar-repurposing` (Tái chế 1 Webinar hoặc Podcast dài thành 15 nội dung đa kênh) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Repurposing One Long-Form Webinar or Podcast into 15 Multi-Channel Assets."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Repurposing is adaptation, not copy-pasting: each asset must fit its native channel's format, hook style, and consumption habit.
- One 45-minute conversation contains 3-5 distinct micro-arguments; each micro-argument should fuel its own standalone post or clip.
- Clean and timestamp the transcript first so quotes, stats, and video timecodes stay 100% accurate.
- Tie the written pillar recap back to an indexable SEO URL so ephemeral social clips drive durable search equity.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Source Recording & Transcript** | Full transcript (with speaker labels and timestamps) plus video/audio link of the webinar or podcast. |
| **Guest / Speaker Details** | Speaker names, titles, handles, and approved takeaways or sensitive topics to omit. |
| **Target Channels** | Active channels across SEO blog, newsletter, LinkedIn, X, and vertical short-form video. |
| **Primary Conversion Offer** | On-demand replay page, template download, or product CTA to link where appropriate. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Source Recording & Transcript": "<Full transcript (with speaker labels and timesta>",
  "Guest / Speaker Details": "<Speaker names, titles, handles, and approved tak>",
  "Target Channels": "<Active channels across SEO blog, newsletter, Lin>",
  "Primary Conversion Offer": "<On-demand replay page, template download, or pro>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit Transcript and Extract 5 Core Gems
  - Read the timestamped transcript to tag 5 distinct insights: 1 overarching framework, 2 contrarian takes, 1 tactical how-to, and 1 story/metric.
  - Mark exact `[MM:SS - MM:SS]` clip boundaries for video editing.

### Step 2: Produce the Long-Form Written Assets (Assets 1-3)
  - Asset 1: SEO-structured recap guide (not a raw transcript dump) targeting a clear keyword with H2/H3 takeaways.
  - Asset 2: Newsletter deep-dive issue summarizing the sharpest insight + replay link; Asset 3: Sales/CS 1-page key-takeaways brief.

### Step 3: Script Short-Form Video Clips (Assets 4-7)
  - Select 4 self-contained 30-60s video moments, writing a custom 3-second on-screen hook and caption for each.
  - Verify each clip starts cleanly without 'As I was saying earlier...'.

### Step 4: Draft Platform-Native Social Posts (Assets 8-14)
  - Write 3 LinkedIn text posts, 1 LinkedIn carousel outline (6-8 slides), 2 X standalone posts, and 1 X thread.
  - Ensure each post focuses on ONE micro-argument rather than summarizing the whole hour.

### Step 5: Build Visual Quote Cards & Distribution Schedule (Asset 15)
  - Pull 2-3 verbatim high-signal quotes for clean graphic cards or audiograms and tag speakers for amplification.
  - Map all 15 assets onto a 3-week staggered publishing calendar.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 1-to-15 Asset Mix: 1 SEO Guide + 1 Newsletter + 1 Internal Brief + 4 Video Clips + 3 LinkedIn Posts + 1 Carousel + 3 X Posts/Thread + 1 Quote-Card Set.
- Self-Contained Clip Rule: Every 30-60s video clip must deliver a complete setup and payoff without requiring the viewer to watch the full webinar.
- Speaker Tagging Rule: Verify all attributed quotes against the exact timestamped transcript.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Publishing a raw 8,000-word unedited transcript as a blog post and expecting it to rank.
- [!] Posting all 15 assets on the same day instead of spacing them over 2-3 weeks.
- [!] Cutting video clips that start mid-sentence with zero context.

### Verification Checklist
- [ ] Timestamped Transcript Highlight Map identifying the 5 core insights and 4 video clip ranges.
- [ ] Complete copy for all 15 multi-channel assets (SEO article outline/draft, newsletter, 4 clip hooks, 7 social posts, quote cards).
- [ ] 3-week staggered distribution calendar with speaker-tagging notes.
- [ ] Quote-accuracy and link-tracking verification check.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-podcast-webinar-repurposing.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-podcast-webinar-repurposing` (Windows) or `~/.gemini/config/plugins/seo-podcast-webinar-repurposing` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-podcast-webinar-repurposing/` into `.agents/skills/seo-podcast-webinar-repurposing` or `.claude/skills/seo-podcast-webinar-repurposing`.

### Repository Layout / Cấu trúc tệp
```text
seo-podcast-webinar-repurposing/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-podcast-webinar-repurposing/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
