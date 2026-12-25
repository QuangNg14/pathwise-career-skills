# Pathwise Career Coach

Seven free skills for students applying to internships and new grad jobs. They work in Claude Code and Claude, in English or Vietnamese. You need Claude, but no Pathwise account.

| Skill | Use it for |
|---|---|
| `resume-full-review` | Review and score a whole resume, rewrite it, add comments to the PDF |
| `resume-bullet-coach` | Rewrite resume bullets, tailor them to a job description, find real numbers |
| `behavioral-story-coach` | Turn something that happened to you into a STAR answer, build a story bank, run a mock |
| `oa-drill` | Plan for an online assessment, drill one topic, debug failing hidden tests |
| `coding-interview-prep` | Mock coding interviews, questions about your own resume, rounds where AI is allowed |
| `design-interview-prep` | Mock class design and system design rounds, feedback on your design |
| `company-interview-brief` | Day-by-day interview plan that separates what is confirmed from what you still need to check |

The skills are written to never invent your experience, numbers or a company's process. Gaps show up as `[brackets]` or questions for you. They can still make mistakes, so read every line before you send it.

## Quick start (60 seconds)

**Claude Code.** In a session, run these two lines:

```text
/plugin marketplace add QuangNg14/pathwise-career-skills
/plugin install pathwise-career@pathwise
```

Then just ask:

```text
Make this resume bullet stronger: "Helped build the sign-up page for our club website"
```

**Claude (web or desktop).** Turn on code execution under Settings > Capabilities. Download the skill you want from the [latest release](https://github.com/QuangNg14/pathwise-career-skills/releases/latest) and keep it as a zip. Upload it from the Plugins page (Add), or from Customize > Skills if that is what your sidebar shows. Then ask the same way.

## Bắt đầu trong 60 giây

**Claude Code.** Trong một phiên làm việc, chạy hai dòng sau:

```text
/plugin marketplace add QuangNg14/pathwise-career-skills
/plugin install pathwise-career@pathwise
```

Sau đó cứ hỏi như bình thường:

```text
Sửa giúp mình dòng CV này: "Tham gia làm trang đăng ký cho website câu lạc bộ"
```

**Claude (web hoặc app).** Bật code execution trong Settings > Capabilities. Tải skill bạn cần từ [bản phát hành mới nhất](https://github.com/QuangNg14/pathwise-career-skills/releases/latest) về máy và giữ nguyên file zip. Tải file đó lên ở trang Plugins (nút Add), hoặc ở Customize > Skills nếu thanh bên của bạn hiện mục đó. Rồi hỏi tương tự.

Thử thêm:

- "Mình sắp phỏng vấn behavioral, giúp mình kể chuyện theo STAR: ..."
- "3 ngày nữa mình làm OA, mỗi ngày học được 2 tiếng. Lên kế hoạch giúp mình."
- "Tuần sau mình phỏng vấn thực tập ở một công ty nhỏ, chuẩn bị gì?"

Skill được viết để không tự bịa kinh nghiệm, con số hay quy trình của công ty. Chỗ còn thiếu sẽ nằm trong `[ngoặc vuông]` hoặc thành câu hỏi cho bạn. Bạn vẫn nên đọc lại từng dòng trước khi gửi.

## More

Mentoring from Pathwise: [pathwiseprep.com](https://pathwiseprep.com)

## For maintainers

- The plugin is only `plugin/` plus `.claude-plugin/marketplace.json`. Other folders are not installed.
- Install from a local folder: `claude plugin marketplace add ./` then `claude plugin install pathwise-career@pathwise`.
- Release zips: `python3 scripts/build_zips.py` writes them to `dist/`. Attach them to a GitHub release.
- Checks: `python3 -m unittest discover -s tests`, `claude plugin validate . --strict`, `claude plugin validate plugin --strict`.
